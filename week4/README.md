# 🛡️ PySentinel – Automated Website Monitoring, Failure Detection & Alert System

**PySentinel is a Python-based website monitoring system that automatically checks website availability, measures response times, detects repeated failures, sends alerts, tracks recovery, and displays monitoring results through a Flask-powered web dashboard.**

It helps identify website downtime quickly and provides a clear view of website health through automated monitoring and reporting.

---

## 🎯 Problem Statement

Websites may become unavailable due to server failures, network issues, unexpected errors, or maintenance activities.

Manually checking multiple websites is time-consuming and makes it difficult to identify repeated failures and track website availability.

A reliable automated solution is needed to continuously monitor websites, identify failures, notify users, and present monitoring information in an organized way.

## 💡 Proposed Solution

PySentinel solves this problem by providing an automated monitoring and alert system.

The application checks configured websites at regular intervals, records HTTP status codes and response times, detects consecutive failures, and generates recovery notifications when websites become available again.

A Flask-powered dashboard presents the latest monitoring results in a professional interface.

---

## ⚙️ How the Project Works

1. **Configuration:** Website URLs and monitoring settings are loaded from `config.json`.
2. **Website Checking:** Python Requests sends HTTP requests to each configured website.
3. **Response Analysis:** The application records HTTP status codes, response times, and connection errors.
4. **Failure Detection:** Consecutive failures are tracked for each website.
5. **Alert Generation:** An alert is generated when a website reaches the configured failure threshold.
6. **Recovery Detection:** A recovery notification is generated when a previously alerted website becomes available again.
7. **Logging:** Monitoring activity and alert events are recorded in `alerts.log`.
8. **Dashboard Generation:** An HTML dashboard is updated with the latest monitoring results.
9. **Web Hosting:** Flask serves the dashboard through a local web address.
10. **Automated Testing:** Pytest and mocking are used to test important application behaviour without depending on real internet requests.

---

## ✨ Key Features

- 🌐 Automated website availability monitoring
- ⏱️ Website response-time measurement
- 📡 HTTP status-code detection
- 🚨 Consecutive failure detection
- ♻️ Automatic recovery notifications
- 📝 Monitoring and alert logs
- 📊 Professional dark-themed dashboard
- 📈 Current monitoring success percentage
- 🔄 Automatic dashboard refresh
- 🌍 Flask-based local dashboard server
- 🧪 Automated testing with Pytest
- ⚙️ Customizable monitoring configuration

---

## 🛠️ Technologies Used

| Technology    | Purpose                          |
| ------------- | -------------------------------- |
| Python        | Core application development     |
| Requests      | HTTP requests and website checks |
| Flask         | Local web dashboard server       |
| HTML5         | Dashboard structure              |
| CSS3          | Dashboard styling                |
| JSON          | Configuration management         |
| Logging       | Monitoring and alert history     |
| Pytest        | Automated testing                |
| unittest.mock | Simulated failure testing        |

---

## 📂 Project Structure

```text
PySentinel_Week4/
│
├── main.py
├── app.py
├── website_check.py
├── alert_manager.py
├── report.py
├── config.json
├── requirements.txt
├── alerts.log
├── status.html
├── README.md
│
└── test/
    └── test_pysentinel.py
```

### File Descriptions

| File                 | Responsibility                  |
| -------------------- | ------------------------------- |
| `main.py`            | Main monitoring controller      |
| `app.py`             | Flask dashboard server          |
| `website_check.py`   | Website availability checking   |
| `alert_manager.py`   | Failure and recovery tracking   |
| `report.py`          | HTML dashboard generation       |
| `config.json`        | Website and monitoring settings |
| `requirements.txt`   | Project dependencies            |
| `alerts.log`         | Monitoring and alert records    |
| `status.html`        | Generated status dashboard      |
| `test_pysentinel.py` | Automated test cases            |

---

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd PySentinel_Week4
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start Monitoring

```bash
python main.py watch --every 60
```

The application starts monitoring and launches the Flask dashboard automatically.

### 5. Open the Dashboard

```text
http://127.0.0.1:5000
```

### 6. Stop Monitoring

Press `Ctrl + C` in the terminal.

---

## 🧪 Testing

PySentinel includes automated tests for important application components.

| Test Case          | Purpose                                              |
| ------------------ | ---------------------------------------------------- |
| Alert Threshold    | Verifies alert generation after consecutive failures |
| Alert Counter      | Checks failure counting and recovery reset           |
| Uptime Calculation | Verifies the monitoring success calculation          |
| Website Failure    | Simulates a connection failure using mocking         |

Run the test suite:

```bash
python -m pytest -v
```

---

## ⚠️ Challenges Faced & Solutions

### 1. Handling Website Connection Failures

**Challenge:** Websites may fail to respond because of network errors or connection timeouts.

**Solution:** Used exception handling in Python Requests to capture connection failures and record them as website downtime.

### 2. Avoiding False Alerts

**Challenge:** A temporary connection issue should not immediately generate an alert.

**Solution:** Implemented a consecutive failure counter and configured an alert threshold.

### 3. Detecting Website Recovery

**Challenge:** Identifying when a previously unavailable website becomes operational again.

**Solution:** Implemented recovery tracking to reset the failure counter and generate a recovery notification.

### 4. Generating a Dynamic Status Dashboard

**Challenge:** Presenting website monitoring results in a clear and organized format.

**Solution:** Generated an HTML dashboard using Python with CSS styling and automatic refresh functionality.

### 5. Integrating Flask with the Monitoring Application

**Challenge:** Making the dashboard accessible through a local web address while monitoring continues.

**Solution:** Integrated Flask with the main application using a background thread.

### 6. Testing Without Real Internet Requests

**Challenge:** Testing website failures without depending on actual network conditions.

**Solution:** Used Pytest and `unittest.mock` to simulate connection failures and verify application behaviour.

---

## 📊 Dashboard Overview

The PySentinel dashboard provides:

- Total monitored websites
- Operational and unavailable website counts
- Latest monitoring success percentage
- HTTP response status
- Website response time
- Last checked timestamp

_Dashboard screenshot can be added here after capturing the actual running application._

---

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Python application development
- HTTP requests and exception handling
- Automated monitoring systems
- Alert management and recovery tracking
- Flask web application integration
- HTML and CSS dashboard development
- Automated software testing
- Git and GitHub project management

---

## 🔮 Future Enhancements

- Historical uptime analytics
- Email notifications
- Database integration for monitoring history
- Interactive performance charts
- Cloud deployment
- User authentication for dashboard access

---

## 👩‍💻 Project Information

**Project:** PySentinel – Week 4

**Category:** Python Automation & Web Monitoring

**Core Technologies:** Python, Flask, Requests, HTML, CSS and Pytest

**Objective:** To build an automated website monitoring solution that detects downtime, manages alerts, identifies recovery, and presents website health information through a web dashboard.

---

**PySentinel – Monitor Smart. Detect Early. Stay Informed.**

