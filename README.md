````markdown
# 🔐 Port Scanner

A **fast and simple multithreaded port scanner** built using **Python** for learning **ethical hacking, networking, and cybersecurity fundamentals**.

This project is ideal for beginners who want to understand how real-world port scanners work using Python.

---

## 🚀 Features
- Fast **multithreaded scanning**
- Scan **single or multiple targets**
- **Banner grabbing** (service detection)
- **Colored terminal output**
- **Timeout handling** (no hanging scans)
- Scan results saved to a file

---

## 🛠️ Requirements
- Python 3.x  
- Optional (for colored output):
  ```bash
  pip install termcolor
````

---

## ▶️ How to Run

```bash
python portscanner.py
```

### Example Input

```
Enter Target(s): 192.168.1.1, scanme.nmap.org
Enter Number of Ports: 1000
```

---

## 📂 Output

* Open ports are printed in the terminal
* Results are saved in:

```
scan_results.txt
```

---

## 📚 What You Will Learn

* Python socket programming
* Multithreading with `ThreadPoolExecutor`
* Basic network reconnaissance
* How port scanners work internally

---

## ⚠️ Disclaimer

This tool is created **for educational purposes only**.
Do **NOT** use it on networks or systems without proper authorization.

---
