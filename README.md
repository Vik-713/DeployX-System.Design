# DeployX — Cloud Deployment Simulation System

A Python-based CLI simulation of a cloud deployment platform supporting automated deployments, rollback, health monitoring, configuration management, and deployment history.

---

## Project Overview

DeployX simulates a cloud-native deployment system similar to systems used by Google and Amazon. It demonstrates:

- A multi-stage CI/CD pipeline (Build → Test → Deploy → Health Check)
- Automated rollback on deployment failure
- Health monitoring with metric thresholds
- Deployment metadata and log storage using SQLite
- Application version and configuration management

---

## Project Structure

```
deployx/
├── main.py        # Entry point and CLI menu
├── db.py          # Database initialization and connection
├── models.py      # Application, Deployment, Log, Config classes
├── deployer.py    # Deployment and rollback pipeline logic
├── monitor.py     # Health check simulation
├── deployx.db     # Auto-created SQLite database on first run
└── README.md
```

---

## Technology Stack

| Component       | Technology         |
|-----------------|--------------------|
| Language        | Python 3.x         |
| Database        | SQLite3 (built-in) |
| Dependencies    | None (stdlib only) |

---

## Setup Instructions

### Prerequisites

- Python 3.7 or higher
- No external packages required

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/deployx.git
cd deployx

# 2. Run the application
python main.py
```

The database (`deployx.db`) is created automatically on first run.

---

## Execution Steps

1. Run `python main.py`
2. Choose **1** to add an application (e.g., name: `myapp`)
3. Choose **2** to deploy it with a version (e.g., `v2.0`)
4. Watch the pipeline run through Build → Test → Deploy → Health Check
5. If deployment fails, rollback is triggered automatically
6. Choose **3** to view deployment history
7. Choose **6** to view logs with severity levels

---

## Menu Options

| Option | Description                        |
|--------|------------------------------------|
| 1      | Add a new application              |
| 2      | Deploy an application to a version |
| 3      | View deployment history            |
| 4      | View all registered applications   |
| 5      | Set a configuration key-value pair |
| 6      | View application logs              |
| 7      | Exit                               |

---

## Database Tables

| Table          | Purpose                                         |
|----------------|-------------------------------------------------|
| `applications` | Stores app names and current deployed version   |
| `deployments`  | Records every deploy, rollback, and failure     |
| `configs`      | Key-value configuration store per application  |
| `logs`         | Timestamped logs with INFO/WARNING/ERROR levels |

---

## GitHub Repository

[https://github.com/<your-username>/deployx](https://github.com/<your-username>/deployx)

> Replace `<your-username>` with your actual GitHub username after uploading.