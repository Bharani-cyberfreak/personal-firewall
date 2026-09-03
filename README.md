# 🔐 Personal Firewall – Python Based

## 📌 Project Overview
This project is a **Personal Firewall Simulator** built using **Python**. It allows users to simulate monitoring network traffic by manually entering IP addresses and port numbers. The script then checks these inputs against predefined blocking rules and logs the activity.

It is designed as a **learning and internship project** to understand how basic firewall logic works, how security rules are applied programmatically, and how to log network events.

---

## 🎯 Objectives
- Understand basic network security and firewall concepts.
- Implement filtering logic using Python.
- Learn how to log events for auditing purposes.
- Gain hands-on experience with cybersecurity concepts.

---

## 🛠️ Tools & Technologies Used
- **Programming Language:** Python 3.x
- **Core Concepts:** Input validation, logic-based filtering, file I/O logging.
- **Version Control:** Git & GitHub

*(Future enhancement: Real-time network packet interception and integration with Linux `iptables`)*

---

## ⚙️ How It Works
The script runs interactively in the terminal:
1. It prompts you to enter a target IP address and Port number.
2. It checks these values against a hardcoded list of `BLOCKED_IPS` (e.g., `192.168.1.100`) and `BLOCKED_PORTS` (e.g., `23`, `445`).
3. It prints whether the connection is **ALLOWED** or **BLOCKED**.
4. Every simulated connection attempt is logged with a timestamp in a `firewall.log` file.

---

## ▶️ Setup & Usage

### Prerequisites
- Python 3.x installed on your system.

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Bharani-cyberfreak/Personal-Firewall.git
   cd Personal-Firewall
   ```

### Running the Simulator
2. Execute the python script:
   ```bash
   python firewall.py
   ```
3. Follow the on-screen prompts:
   ```
   Personal Firewall Started
   Type 'exit' to stop
   Enter IP address: 192.168.1.50
   Enter Port number: 80
   Connection ALLOWED
   ```

4. To view the logs, open `firewall.log` (created automatically in the same directory):
   ```bash
   cat firewall.log
   ```

## 📄 License
MIT License (Suggested)
