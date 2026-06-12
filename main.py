from db import init_db
from models import Application, Deployment, Log, Config
from deployer import deploy


def print_separator():
    print("=" * 45)


def menu():
    print_separator()
    print("         DeployX - Cloud Deployment CLI")
    print_separator()
    print("  1. Add Application")
    print("  2. Deploy Application")
    print("  3. View Deployment History")
    print("  4. View All Applications")
    print("  5. Set App Config")
    print("  6. View Logs")
    print("  7. Exit")
    print_separator()


def add_application():
    name = input("  Application Name : ").strip()
    if not name:
        print("  [Error] Name cannot be empty.")
        return
    app = Application(name)
    if app.insert():
        Config.set(name, "replicas", "2")
        Config.set(name, "region", "us-east-1")
        print(f"  [OK] Application '{name}' added. Default version: v1.0")
    else:
        print(f"  [Error] Application '{name}' already exists.")


def deploy_application():
    app_name = input("  Application Name : ").strip()
    version  = input("  Version          : ").strip()
    if not app_name or not version:
        print("  [Error] Both fields are required.")
        return
    deploy(app_name, version)


def view_history():
    app_name = input("  Filter by App Name (leave blank for all) : ").strip() or None
    records = Deployment.fetch_all(app_name)
    if not records:
        print("  No deployment history found.")
        return
    print_separator()
    print(f"  {'App':<15} {'Version':<10} {'Status':<15} {'Failed At':<15} {'Timestamp'}")
    print("-" * 80)
    for r in records:
        print(f"  {r[0]:<15} {r[1]:<10} {r[2]:<15} {str(r[3]):<15} {r[4]}")


def view_applications():
    rows = Application.fetch_all()
    if not rows:
        print("  No applications found.")
        return
    print_separator()
    print(f"  {'Name':<20} {'Current Version':<18} {'Created At'}")
    print("-" * 70)
    for r in rows:
        print(f"  {r[0]:<20} {r[1]:<18} {r[2]}")


def set_config():
    app_name = input("  Application Name : ").strip()
    key      = input("  Config Key       : ").strip()
    value    = input("  Config Value     : ").strip()
    if not app_name or not key or not value:
        print("  [Error] All fields are required.")
        return
    Config.set(app_name, key, value)
    print(f"  [OK] Config saved: {key} = {value}")


def view_logs():
    app_name = input("  Filter by App Name (leave blank for all) : ").strip() or None
    logs = Log.fetch_all(app_name)
    if not logs:
        print("  No logs found.")
        return
    print_separator()
    print(f"  {'App':<15} {'Level':<10} {'Message':<40} {'Timestamp'}")
    print("-" * 90)
    for r in logs:
        print(f"  {r[0]:<15} {r[2]:<10} {r[1]:<40} {r[3]}")


def main():
    init_db()

    while True:
        menu()
        choice = input("  Enter choice: ").strip()

        if   choice == "1": add_application()
        elif choice == "2": deploy_application()
        elif choice == "3": view_history()
        elif choice == "4": view_applications()
        elif choice == "5": set_config()
        elif choice == "6": view_logs()
        elif choice == "7":
            print("  Exiting DeployX. Goodbye!")
            break
        else:
            print("  [Error] Invalid choice.")


if __name__ == "__main__":
    main()