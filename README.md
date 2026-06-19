<div align="center">
  <img src="./logo.png" alt="RinMukti Logo" width="160">

  <h1>😂 RinMukti</h1>

  <p align="center">
    <b>A Premium Social Prank Dashboard for Friendly Debt Reminders</b>
    <br />
    <i>Turn forgotten chai bills and pending treats into harmless public jokes.</i>
  </p>

  <p align="center">
    <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
    <img src="https://img.shields.io/badge/UI-Glassmorphic-purple?style=for-the-badge" alt="UI">
    <img src="https://img.shields.io/badge/Automation-Selenium-green?style=for-the-badge" alt="Automation">
    <img src="https://img.shields.io/badge/Platform-Windows-black?style=for-the-badge&logo=windows" alt="Windows">
  </p>

  <h4>
    <a href="#-why-rinmukti">Why RinMukti?</a> •
    <a href="#-feature-suite">Features</a> •
    <a href="#-installation--setup">Installation</a> •
    <a href="#-tech-stack">Tech Stack</a>
  </h4>
</div>

---
<div align="center">

### 💸 Ready to Prank Your Friend to Recover Your Money?

<a href="https://github.com/JaiServanaBhava/RinMukti-Premium-Social-Pranks-Engine/releases/download/v1.0.0/RinMukti.exe">
  <img src="https://img.shields.io/badge/⬇%20Download-RinMukti%20for%20Windows-2ea44f?style=for-the-badge" alt="Download RinMukti">
</a>

<br>

😂 **Prank Your Friends** • 💸 **Fake Debt Reminders** • 🚀 **One-Click Fun**

</div>

# 🌟 Why RinMukti?

RinMukti (ऋणमुक्ति — Liberation from Debt) is a desktop prank utility designed for light-hearted social interactions among friends.

Instead of repeatedly reminding someone about a forgotten tea bill, food payment, or outing contribution, RinMukti automates the process by posting a humorous reminder on a selected social media post.

The goal is simple:

* Keep the joke alive.
* Make the reminder memorable.
* Create funny moments among friends.

---

# 💎 Key Advantages

### 🎭 Humor-First Design

Built specifically for harmless social pranks and friendly interactions.

### 🖥 Premium Desktop Experience

Modern glassmorphic interface designed for a clean and polished workflow.

### ⚡ Fast Execution

Launch a prank campaign in seconds from a single dashboard.

### 💾 Persistent Local Storage

Configuration and session information remain available between launches.

### 📦 Portable Deployment

Can be packaged into a standalone executable for easy distribution.

---

# 🛠 Feature Suite

## 🎯 Target Management

* Username-based target selection
* Custom reminder amount configuration
* Saved prank profiles
* Quick launch workflow

## 🤖 Automation Engine

* Automated browser interaction
* Latest post targeting workflow
* Custom comment templates
* Background task execution

## 💬 Dynamic Reminder System

Example reminders:

```text
Bhai photo toh mast hai 😎
Par mere ₹2500 kab wapas kar raha hai? 💸
```

```text
Trip ki photos upload ho gayi 📸
Ab payment bhi upload kar do 😭
```

```text
Style toh billionaire wali hai 😎
Lekin chai ke ₹120 abhi bhi pending hain 💀
```

## 💾 Persistent Storage Layer

* Local configuration storage
* Saved target history
* Session persistence
* Runtime configuration management

---

# 🏗 Architecture

```text
┌─────────────────────────┐
│ Glassmorphic Desktop UI │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│ Prank Management Engine │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│ Browser Automation Layer│
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│ Session & Data Storage  │
└─────────────────────────┘
```

---

# 📂 Storage Structure

```text
C:\Users\<Username>\AppData\Local\RinMukti

├── debtors.json
├── settings.json
├── logs
└── session_data
```

All application data is stored locally on the host machine.


# 🚀 Installation & Setup

## Prerequisites

```bash
pip install pywebview selenium
```

## Run From Source

```bash
python main.py
```

## Build Executable

```bash
pyinstaller --onefile --windowed main.py
```

---

# 💻 Developer Notes

```text
rinmukti/
│
├── main.py
├── ui.py
├── automation.py
├── storage.py
├── debtors.json
│
├── assets/
│   ├── logo.png
│   └── themes/
│
└── session/
```

---

# 🔧 Tech Stack

* Python
* Selenium
* PyWebView
* JSON Storage
* PyInstaller

---

# ⚠ Disclaimer

RinMukti is intended for harmless entertainment among friends. Users are responsible for ensuring that any automated interactions comply with the terms of service of the platforms they use.

---

# 👨‍💻 Author

Created with ☕, humor, and unpaid chai bills.
