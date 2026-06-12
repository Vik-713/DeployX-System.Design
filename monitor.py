import random
from models import Log


HEALTH_THRESHOLDS = {
    "cpu_usage":    80,   # percent
    "memory_usage": 75,   # percent
    "uptime":       99.5  # percent
}


def health_check(app_name):
    """
    Simulates a health check by generating random metrics
    for CPU usage, memory usage, and uptime.
    Returns True if all metrics are within acceptable thresholds.
    """

    metrics = {
        "cpu_usage":    round(random.uniform(10, 95), 2),
        "memory_usage": round(random.uniform(20, 90), 2),
        "uptime":       round(random.uniform(95, 100), 2)
    }

    print("\n  [Monitor] Health Check Results:")
    print(f"    CPU Usage    : {metrics['cpu_usage']}%  (threshold < {HEALTH_THRESHOLDS['cpu_usage']}%)")
    print(f"    Memory Usage : {metrics['memory_usage']}%  (threshold < {HEALTH_THRESHOLDS['memory_usage']}%)")
    print(f"    Uptime       : {metrics['uptime']}%  (threshold > {HEALTH_THRESHOLDS['uptime']}%)")

    healthy = (
        metrics["cpu_usage"]    < HEALTH_THRESHOLDS["cpu_usage"] and
        metrics["memory_usage"] < HEALTH_THRESHOLDS["memory_usage"] and
        metrics["uptime"]       > HEALTH_THRESHOLDS["uptime"]
    )

    status = "HEALTHY" if healthy else "UNHEALTHY"
    print(f"  [Monitor] Application Status: {status}")

    Log(
        app_name,
        f"Health check: CPU={metrics['cpu_usage']}% MEM={metrics['memory_usage']}% UPTIME={metrics['uptime']}% => {status}",
        level="INFO" if healthy else "WARNING"
    ).insert()

    return healthy