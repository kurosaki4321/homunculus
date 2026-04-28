# 🧠 Homunculus

### Intelligent Internal Network Security Scanner

Homunculus is a lightweight, self-learning network security tool designed to perform **internal vulnerability assessments** safely and efficiently. It focuses strictly on **private network ranges**, helping identify insecure services, exposed ports, and common misconfigurations.

---

## ⚠️ Disclaimer

This tool is intended for:

* ✅ Personal use
* ✅ Internal network auditing
* ✅ Authorized environments only

**Do NOT use Homunculus on networks you do not own or have explicit permission to scan.**

---

## ✨ Features

### 🛡️ Vulnerability Scanning

* Scans internal/private networks only (e.g. `192.168.x.x`, `10.x.x.x`)
* Detects open ports and running services
* Flags insecure protocols:

  * Telnet (critical)
  * FTP (insecure)
  * HTTP (unencrypted)
* Basic OS fingerprinting (TTL-based)

---

### ⚡ Fast Scanning

* Multi-threaded port scanning
* Configurable scan limits
* Optimized for small–medium internal networks

---

### 🧠 Pattern Learning

* Stores user-defined security patterns
* Persistent memory across sessions
* Helps track recurring issues

---

### 📊 Reporting

* Console output with severity levels
* Saved reports:

  ```
  C:\ProgramData\Homunculus\reports
  ```
* Summary includes:

  * Total hosts scanned
  * Vulnerable hosts
  * Issue severity breakdown

---

## 🚀 Installation

### Requirements

* Python 3.8+
* Windows (tested environment)

### Setup

```bash
git clone <your-repo-url>
cd homunculus
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the tool:

```bash
python homunculus.py
```

---

## 💻 Commands

| Command        | Description                     |
| -------------- | ------------------------------- |
| `scan network` | Full vulnerability scan         |
| `quick scan`   | Fast scan of common ports       |
| `status`       | System health & security status |
| `reports`      | List saved reports              |
| `learn <text>` | Teach a new pattern             |
| `memory`       | View learned patterns           |
| `clear`        | Clear console                   |
| `help`         | Show command menu               |
| `quit`         | Exit                            |

---

## 🔍 Example

```
> scan network

[+] Starting vulnerability assessment...
[+] Found 25 hosts

Scanning 192.168.1.10...
⚠️  Telnet detected (CRITICAL)
⚠️  HTTP detected (unencrypted)
```

---

## 🧱 Project Structure

```
homunculus/
│
├── homunculus.py
├── README.md
├── requirements.txt
└── reports/
```

---

## 🔒 Security Approach

Homunculus enforces:

* ✅ Private IP range scanning only
* ✅ Guest network exclusion
* ✅ Lightweight, non-intrusive checks
* ❌ No exploitation
* ❌ No external scanning

---

## 🛠️ Configuration

You can modify:

* Excluded subnets (guest networks)
* Max hosts scanned
* Ports list
* Scan timeout

Inside:

```python
VulnerabilityScanner.__init__()
```

---

## 📈 Roadmap

* [ ] Service version detection
* [ ] CVE lookup integration
* [ ] Web dashboard
* [ ] Scan history comparison
* [ ] Export to JSON/HTML

---

## 🤝 Contributing

Contributions are welcome. Suggestions, improvements, and fixes are encouraged.

---

## 📄 License

MIT License

---

## 🧠 About

Homunculus is designed to be:

* Simple enough for personal use
* Powerful enough for meaningful insights
* Safe by default

---

**Stay secure. Scan responsibly.**
