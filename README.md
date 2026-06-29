# 🚀 Feature Flag & Remote Configuration Engine

> A lightweight, self-hosted feature flag and remote configuration management system built with Python and Flask — enabling dynamic feature control without redeployment.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Tech Stack](#-tech-stack)
- [Installation](#-installation)
- [Running the System](#-running-the-system)
- [Example Workflow](#-example-workflow)
- [API Reference](#-api-reference)
- [Configuration Format](#-configuration-format)
- [Feature Flags](#-feature-flags)
- [Remote Configuration](#-remote-configuration)
- [Percentage Rollouts](#-percentage-rollouts)
- [User Group Targeting](#-user-group-targeting)
- [Screenshots](#-screenshots)
- [Future Improvements](#-future-improvements)
- [Suggested Improvements](#-suggested-improvements)
- [Project Rating](#-project-rating)

---

## 🧭 Overview

Modern software teams need the ability to ship code continuously while controlling what users actually experience. **Feature Flag & Remote Configuration Engine** provides a simple yet powerful solution: a central server that stores feature states and configuration values, an admin dashboard to manage them in real time, and a client application that polls for updates automatically.

This system allows you to:

- **Enable or disable application features** without touching source code or restarting services
- **Roll out features gradually** to a percentage of users to reduce risk
- **Target specific user groups** (e.g., `beta`, `developer`, `premium`) before a full release
- **Update remote configuration variables** such as welcome messages or support emails from a central dashboard

This is the same pattern used by production systems at companies like LaunchDarkly, Unleash, and Optimizely — implemented here from scratch as a self-hosted system.

---

## ✨ Features

### 🏳️ Feature Flag Management
- Toggle feature flags ON / OFF from the dashboard
- Add new feature flags dynamically
- Delete existing feature flags
- Boolean-typed flags with strict validation on the server

### ⚙️ Remote Configuration
- Store and update non-boolean configuration variables (strings, numbers)
- Add, edit, and delete config variables from the dashboard
- Changes reflected immediately in polling clients

### 📊 Admin Dashboard
- Real-time summary: total flags, enabled/disabled counts, config variable count
- Color-coded flag status (green = ON, red = OFF via Colorama)
- Interactive CLI menu with labeled actions
- Input validation with clear error messages

### 📱 Client Application
- Polls the server every 2 seconds for the latest config
- Resolves each flag's effective value by applying rollout and group logic
- Displays feature flag statuses and config variables in a clean terminal UI

### 🎯 Percentage Rollouts
- Assign a rollout percentage per flag (e.g., 10%)
- Deterministic user bucketing using `USER_ID % 100`
- Rollout logic applied **on top of** the base flag value

### 👥 User Group Targeting
- Restrict features to specific groups (e.g., `beta`, `developer`, `premium`)
- Group targeting applied **after** rollout logic — both conditions must be satisfied
- Multiple groups supported per flag

---

## 🏗️ Architecture

```mermaid
graph TD
    A[Admin Dashboard<br/>dashboard.py] -->|HTTP POST| B[Flask Server<br/>server.py]
    C[Client App<br/>client.py] -->|HTTP GET| B
    B -->|Read / Write| D[(config.json)]
    B -->|JSON Response| C
    B -->|JSON Response| A
```

### Request Flow

```mermaid
sequenceDiagram
    participant D as Dashboard
    participant S as Flask Server
    participant F as config.json
    participant C as Client

    D->>S: POST /toggle {"flag": "dark_mode"}
    S->>F: Read config
    F-->>S: Current state
    S->>F: Write toggled state
    S-->>D: {"flag": "dark_mode", "new_value": true}

    loop Every 2 seconds
        C->>S: GET /config
        S->>F: Read config
        F-->>S: Full config object
        S-->>C: JSON config payload
        C->>C: Apply rollout % and group logic
        C->>C: Render terminal UI
    end
```

### Client-Side Flag Resolution

```mermaid
flowchart TD
    A[Fetch config from /config] --> B{Is flag a boolean?}
    B -- No --> Z[Display as config variable]
    B -- Yes --> C{Flag in rollouts?}
    C -- No --> D[Use raw flag value]
    C -- Yes --> E{USER_ID % 100 < rollout_%?}
    E -- No --> F[DISABLED]
    E -- Yes --> G{Flag in groups?}
    G -- No --> D
    G -- Yes --> H{USER_GROUP in allowed groups?}
    H -- No --> F
    H -- Yes --> D
    D --> I{Raw value = true?}
    I -- Yes --> J[ENABLED]
    I -- No --> F
```

---

## 📁 Project Structure

```
feature-flag-engine/
│
├── server.py         # Flask REST API — reads/writes config.json, exposes endpoints
├── dashboard.py      # Admin CLI dashboard — manages flags and config vars interactively
├── client.py         # Client simulation — polls server, resolves and displays flag states
├── config.json       # Single source of truth for all flags and configuration
├── requirements.txt  # Python dependencies
└── README.md         # Project documentation
```

| File | Role |
|---|---|
| `server.py` | Flask backend. Handles all reads and writes to `config.json`. Exposes REST endpoints consumed by both dashboard and client. |
| `dashboard.py` | Interactive terminal dashboard for administrators. Supports full CRUD on flags and config variables. Uses Colorama for colored output. |
| `client.py` | Simulates an end-user application. Polls `/config` every 2 seconds and resolves each flag's effective value using rollout and group logic. |
| `config.json` | Flat JSON file acting as the data store. Contains boolean feature flags, string config variables, rollout percentages, and group assignments. |
| `requirements.txt` | Declares `flask`, `requests`, and `colorama` as dependencies. |

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| HTTP Client | Requests |
| Terminal UI | Colorama |
| Data Store | JSON file (`config.json`) |
| Communication | REST / HTTP (JSON) |

---

## ⚙️ Installation

### Prerequisites

- Python 3.8 or higher
- pip

### Clone the Repository

```bash
git clone https://github.com/gaurav-j278/feature-flag-engine.git
cd feature-flag-engine
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the System

The system has three components that each run in a separate terminal.

### 1. Start the Flask Server

```bash
python server.py
```

The server starts on `http://127.0.0.1:5000` with debug mode enabled.

### 2. Start the Admin Dashboard

```bash
python dashboard.py
```

Opens the interactive admin CLI where you can manage all flags and config variables.

### 3. Start the Client Application

```bash
python client.py
```

The client begins polling the server every 2 seconds and displays the resolved feature state for `USER_ID = 7` in group `"beta"`.

> **Note:** Start the server first. The dashboard and client both require the server to be running.

---

## 🔄 Example Workflow

This walkthrough shows the full lifecycle of a feature flag — from creation to client-side resolution.

**Step 1 — Server is running and config is loaded:**
```json
{
  "dark_mode": true,
  "new_checkout": true,
  "rollouts": { "new_checkout": 10 },
  "groups": { "dark_mode": ["beta", "developer"] }
}
```

**Step 2 — Dashboard: Toggle `dark_mode` OFF**

Select option `[1]` (assuming `dark_mode` is flag #1). The dashboard sends:
```
POST /toggle  {"flag": "dark_mode"}
```
Server flips the flag and writes to `config.json`.

**Step 3 — Client auto-updates within 2 seconds**

The client fetches the new config and re-evaluates:
```
dark_mode         →  DISABLED  (flag is now false)
new_checkout      →  DISABLED  (USER_ID 7 % 100 = 7, rollout is 10% → ENABLED, but no group restriction)
```

Wait — `new_checkout` has a 10% rollout. `7 % 100 = 7 < 10`, so user 7 **is** in the rollout. It shows `ENABLED`.

**Step 4 — Dashboard: Add a new flag `beta_search`**

Select `[A]`, enter `beta_search`. Server creates the flag as `false`.

**Step 5 — Dashboard: Toggle `beta_search` ON, then restrict to `beta` group**

After toggling via `[1-N]`, the group restriction would be added directly in `config.json` (group targeting via the dashboard UI is a planned improvement — see [Suggested Improvements](#-suggested-improvements)).

---

## 📡 API Reference

All endpoints are served by `server.py` at `http://127.0.0.1:5000`.

### `GET /config`

Returns the full configuration object.

**Response:**
```json
{
  "dark_mode": true,
  "new_checkout": true,
  "welcome_message": "Irasshaimase",
  "rollouts": { "new_checkout": 10 },
  "groups": { "dark_mode": ["beta", "developer"] }
}
```

---

### `POST /toggle`

Flips a boolean feature flag between `true` and `false`.

**Request:**
```json
{ "flag": "dark_mode" }
```

**Response (success):**
```json
{ "flag": "dark_mode", "new_value": false }
```

**Response (error):**
```json
{ "error": "Flag not found" }
```

| Status | Meaning |
|---|---|
| `200` | Flag toggled successfully |
| `400` | Key exists but is not a boolean flag |
| `404` | Flag not found in config |

---

### `POST /add_flag`

Creates a new boolean feature flag, defaulting to `false`.

**Request:**
```json
{ "flag": "new_feature" }
```

**Response (success):**
```json
{ "message": "Flag created", "flag": "new_feature" }
```

**Response (error):**
```json
{ "error": "Flag already exists" }
```

---

### `POST /delete_flag`

Permanently removes a boolean feature flag from config.

**Request:**
```json
{ "flag": "new_feature" }
```

**Response (success):**
```json
{ "message": "flag deleted", "flag": "new_feature" }
```

**Response (error):**
```json
{ "error": "flag not found" }
```

---

### `POST /update`

Replaces the entire configuration object. Used by the dashboard when adding, editing, or deleting config variables.

**Request:** Full config JSON object.

**Response:**
```json
{ "message": "Config updated successfully" }
```

> ⚠️ This endpoint performs a full config overwrite. The dashboard fetches the latest config before every update to avoid overwriting concurrent changes.

---

## 📄 Configuration Format

`config.json` is the single source of truth. It follows a simple, human-readable structure:

```json
{
    "ai_recommendations": false,
    "app_name": "feature-flag-engine",
    "dark_mode": true,
    "mic_check": false,
    "new_checkout": true,
    "randomise": false,
    "smart_notifications": false,
    "welcome_message": "Irasshaimase",
    "support_email": "help@company.com",
    "rollouts": {
        "new_checkout": 10
    },
    "groups": {
        "dark_mode": ["beta", "developer"],
        "smart_notifications": ["premium"]
    }
}
```

| Key Type | How Identified | Purpose |
|---|---|---|
| `boolean` | `isinstance(value, bool)` | Feature flag (ON/OFF) |
| `string` / `number` | Not boolean, not `rollouts`/`groups` | Remote config variable |
| `rollouts` | Reserved key | Maps flag names to rollout percentages |
| `groups` | Reserved key | Maps flag names to allowed user group lists |

---

## 🏳️ Feature Flags

Feature flags are any **boolean** (`true` / `false`) keys in `config.json`. The system identifies them with a simple type check:

```python
if isinstance(value, bool):
    # treat as feature flag
```

This means you can add any boolean to the config and it is automatically recognized as a flag — no schema changes required.

---

## ⚙️ Remote Configuration

Any non-boolean, non-reserved key in `config.json` is treated as a remote configuration variable. These are strings or numbers you want to be able to update without redeployment:

```json
"welcome_message": "Irasshaimase",
"support_email": "help@company.com",
"app_name": "feature-flag-engine"
```

Reserved keys (`rollouts`, `groups`) are excluded from both the flags and config variables views in the dashboard.

---

## 🎯 Percentage Rollouts

Rollouts allow you to enable a feature for only a fraction of your user base. The rollout percentage is stored under the `"rollouts"` key:

```json
"rollouts": {
    "new_checkout": 10
}
```

This means `new_checkout` is enabled for only **10%** of users.

### How the Bucketing Algorithm Works

The client applies this logic:

```python
rollout_percent = rollouts[key]         # e.g., 10
actual_value = (
    value and                           # base flag must be true
    (USER_ID % 100 < rollout_percent)   # user must fall in the bucket
)
```

`USER_ID % 100` produces a value between `0` and `99`. If that value is less than the rollout percentage, the user is in the rollout bucket.

| USER_ID | USER_ID % 100 | In 10% Rollout? |
|---|---|---|
| 5 | 5 | ✅ Yes |
| 7 | 7 | ✅ Yes |
| 15 | 15 | ❌ No |
| 99 | 99 | ❌ No |

> This approach is **deterministic** — the same user always gets the same result — and requires no server-side state.

---

## 👥 User Group Targeting

Group targeting lets you restrict a flag to specific user segments. Groups are stored under the `"groups"` key:

```json
"groups": {
    "dark_mode": ["beta", "developer"],
    "smart_notifications": ["premium"]
}
```

The client applies group logic **after** rollout logic:

```python
if key in groups:
    actual_value = (
        actual_value and
        USER_GROUP in groups[key]
    )
```

Both the rollout condition **and** the group condition must be satisfied for the flag to be `ENABLED`. This allows layered targeting:

| Scenario | Result |
|---|---|
| Flag `true`, no rollout, no group restrictions | ENABLED |
| Flag `true`, in rollout, in group | ENABLED |
| Flag `true`, in rollout, NOT in group | DISABLED |
| Flag `true`, NOT in rollout | DISABLED (regardless of group) |
| Flag `false` | DISABLED (regardless of rollout/group) |

---
## 📸 Screenshots

### Dashboard

The dashboard provides a centralized interface for managing feature flags and remote configuration variables. It also displays statistics, supports CRUD operations, and allows administrators to manage rollouts and user targeting.

![Dashboard](project-images/dashboard.png)

---

### Client Application

The client automatically fetches configuration updates from the server, applies percentage rollout logic and user group targeting, and displays the active feature set without requiring a restart.

![Client](project-images/client.png)

**Dashboard Overview**
```
============================================================
🚀 FEATURE FLAG & REMOTE CONFIGURATION MANAGER
============================================================

Admin User : admin
Server     : ONLINE 🟢

📊 DASHBOARD SUMMARY
------------------------------------------------------------
Total Feature Flags   : 6
Enabled Flags         : 2
Disabled Flags        : 4
Config Variables      : 5

FEATURE FLAGS
------------------------------------------------------------
[1] ai_recommendations             OFF
[2] dark_mode                      ON
[3] mic_check                      OFF
...
```

**Client Application**
```
========================================
 CLIENT APPLICATION
========================================

dark_mode                 ENABLED
new_checkout              ENABLED
smart_notifications       DISABLED

CONFIG VARIABLES
----------------------------------------
app_name                  feature-flag-engine
welcome_message           Irasshaimase
support_email             help@company.com

USER ID: 7
```

---

## 🔮 Future Improvements

These are the natural next steps for this project, prioritized by impact:

| Priority | Improvement | Rationale |
|---|---|---|
| 🔴 High | Web-based dashboard (React / Vue) | Terminal UI limits accessibility and visual clarity |
| 🔴 High | Database storage (SQLite / PostgreSQL) | File-based storage has race conditions under concurrent writes |
| 🔴 High | User authentication and role-based access | Currently anyone who can reach the server can modify all flags |
| 🟡 Medium | WebSocket / SSE for real-time push | Polling every 2 seconds is wasteful; push eliminates latency |
| 🟡 Medium | Audit logs | No history of who changed what and when |
| 🟡 Medium | Dashboard UI for managing rollout % and groups | Currently requires manual `config.json` editing |
| 🟡 Medium | Multiple environments (dev / staging / prod) | Single config file conflates all environments |
| 🟢 Low | Flag scheduling (time-based activation) | Enable flags at a specific date/time automatically |
| 🟢 Low | Metrics and analytics per flag | See how many users are hitting each flag state |
| 🟢 Low | SDK for multiple languages | Embed flag resolution natively instead of HTTP polling |

---





