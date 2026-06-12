import random
import time
from models import Application, Deployment, Log
from monitor import health_check


# Pipeline stages in order
STAGES = ["Build", "Test", "Deploy", "Health Check"]

# Each stage has a 90% chance of passing (realistic failure rate)
STAGE_PASS_RATE = 0.90


def run_stage(stage_name):
    """Simulates a single pipeline stage. Returns True on success."""
    print(f"  [{stage_name}] Running...", end=" ", flush=True)
    time.sleep(0.5)
    passed = random.random() < STAGE_PASS_RATE
    print("PASSED" if passed else "FAILED")
    return passed


def deploy(app_name, version):
    """
    Runs the full deployment pipeline for an application.
    On failure, automatically triggers a rollback to the previous version.
    """

    app = Application.get(app_name)

    if app is None:
        print(f"[Error] Application '{app_name}' not found.")
        return

    old_version = app["current_version"]

    print(f"\n[DeployX] Starting deployment: {app_name} => {version}")
    print("-" * 45)

    failed_stage = None

    for stage in STAGES:

        # Health Check stage is handled by monitor.py
        if stage == "Health Check":
            print(f"  [Health Check] Running...", end=" ", flush=True)
            time.sleep(0.5)
            passed = health_check(app_name)
            if not passed:
                failed_stage = stage
                break
        else:
            if not run_stage(stage):
                failed_stage = stage
                break

    print("-" * 45)

    if failed_stage is None:
        # All stages passed
        Application.update_version(app_name, version)
        Deployment(app_name, version, "Success").insert()
        Log(app_name, f"Deployment {version} succeeded.", level="INFO").insert()
        print(f"[DeployX] Deployment SUCCESSFUL. Current version: {version}")

    else:
        # A stage failed — trigger rollback
        Deployment(app_name, version, "Failed", stage_failed=failed_stage).insert()
        Log(app_name, f"Deployment {version} failed at stage: {failed_stage}.", level="ERROR").insert()
        print(f"\n[DeployX] Deployment FAILED at stage: {failed_stage}")
        rollback(app_name, old_version)


def rollback(app_name, old_version):
    """
    Rolls back an application to its previous version
    by re-running the deployment pipeline with the old version.
    """

    print(f"\n[DeployX] Initiating rollback to {old_version}...")
    print("-" * 45)

    failed_stage = None

    for stage in STAGES:
        if stage == "Health Check":
            print(f"  [Health Check] Running...", end=" ", flush=True)
            time.sleep(0.5)
            passed = health_check(app_name)
            if not passed:
                failed_stage = stage
                break
        else:
            if not run_stage(stage):
                failed_stage = stage
                break

    print("-" * 45)

    if failed_stage is None:
        Application.update_version(app_name, old_version)
        Deployment(app_name, old_version, "Rollback").insert()
        Log(app_name, f"Rollback to {old_version} succeeded.", level="INFO").insert()
        print(f"[DeployX] Rollback SUCCESSFUL. Restored to version: {old_version}")

    else:
        Deployment(app_name, old_version, "Rollback Failed", stage_failed=failed_stage).insert()
        Log(app_name, f"Rollback to {old_version} also failed at stage: {failed_stage}.", level="CRITICAL").insert()
        print(f"[DeployX] Rollback FAILED at stage: {failed_stage}. Manual intervention required.")