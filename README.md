# 🚀 Feature Flag & Remote Configuration Manager

A Flask-based Feature Flag and Remote Configuration Management System that allows applications to enable or disable features dynamically without modifying the source code.

The project includes an **Admin Dashboard** for managing feature flags and configuration variables and a **Client Application** that automatically fetches updates from the server.

---

## 📌 Features

### Feature Flag Management
- Toggle feature flags ON/OFF
- Add new feature flags
- Delete existing feature flags
- Dashboard statistics
- Dynamic feature list

### Remote Configuration
- Add configuration variables
- Edit configuration variables
- Delete configuration variables
- Dynamic configuration updates

### Advanced Features
- Percentage Rollouts
  - Enable a feature for only a percentage of users (e.g., 10%)
- User Group Targeting
  - Enable features only for specific user groups
- Automatic client updates through periodic polling

---

## 🛠 Tech Stack

- Python 3
- Flask
- Requests
- Colorama
- JSON

---

## 📁 Project Structure

```
feature-flag-engine/
│
├── server.py          # Flask backend
├── dashboard.py       # Admin dashboard
├── client.py          # Client application
├── config.json        # Feature flags and remote configuration
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone <repository-url>
cd feature-flag-engine
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Start the Flask Server

```bash
python server.py
```

### Start the Dashboard

Open another terminal:

```bash
python dashboard.py
```

### Start the Client

Open another terminal:

```bash
python client.py
```

---

## 📂 Example Configuration

```json
{
    "dark_mode": true,
    "new_checkout": true,
    "welcome_message": "Welcome Back",

    "rollouts": {
        "new_checkout": 10
    },

    "groups": {
        "dark_mode": ["beta", "developer"]
    }
}
```

---

## 🎯 How It Works

### Feature Flags

Feature flags enable or disable application features without changing code.

Example:

```
dark_mode = ON
```

---

### Remote Configuration

Configuration variables store values such as:

- Welcome message
- App name
- Support email

These values can be modified from the dashboard and are automatically reflected in the client.

---

### Percentage Rollouts

A feature can be enabled for only a percentage of users.

Example:

```
Rollout = 10%
```

Only users satisfying:

```
USER_ID % 100 < 10
```

will receive the feature.

---

### User Groups

Features can also be enabled only for selected groups.

Example:

```
beta
developer
premium
```

Only users belonging to the specified group receive the feature.

---

## 📊 Dashboard Capabilities

- View all feature flags
- View all configuration variables
- Add/Delete Feature Flags
- Add/Edit/Delete Configuration Variables
- Dashboard statistics
- User-friendly interface
- Success and error notifications

---

## 📱 Client Capabilities

- Automatically fetch latest configuration
- Display enabled/disabled features
- Display remote configuration values
- Respect rollout percentages
- Respect user group targeting

---

## 🚀 Future Improvements

- Web-based dashboard
- User authentication
- Database storage (SQLite/PostgreSQL)
- WebSocket support for true real-time updates
- Audit logs
- Multiple environments (Development, Staging, Production)

---

## 👨‍💻 Author

Developed as a Feature Flag & Remote Configuration Management System using Python and Flask.