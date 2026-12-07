# 🛡️ Phishing Detection System

A Python-based Phishing Detection Web Application that analyzes URLs and identifies suspicious characteristics using rule-based detection techniques.

## 📌 Project Overview

The Phishing Detection System is designed to help users identify potentially suspicious URLs. It analyzes different URL characteristics, calculates a risk score, and displays the result through a user-friendly web interface.

The application is developed using Python and Flask, with HTML and CSS for the frontend.

## ✨ Features

- URL analysis using rule-based detection.
- Risk score calculation from 0 to 100.
- Three risk classifications:
  - LOW RISK
  - MEDIUM RISK
  - HIGH RISK
- Detection of suspicious keywords.
- Identification of URLs without HTTPS.
- Detection of IP-based URLs.
- Identification of known URL shorteners.
- Simple and user-friendly web interface.

## 📸 Project Screenshots

### Home Page
![Home Page](screenshots/url%20detection1.png)

### URL Analysis Result
![Analysis Result](screenshots/url-detection2.png)


## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Webpage structure |
| CSS | Webpage styling |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Phishing-Detection-System/
│
├── app.py
├── phishing_detector.py
├── README.md
├── .gitignore
│
└── templates/
    └── index.html
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rakshithayalla10/Phishing-Detection-System.git
```

### 2. Open the project folder

```bash
cd Phishing-Detection-System
```

### 3. Install Flask

```bash
python -m pip install flask
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in browser

Visit:

```text
http://127.0.0.1:5000
```

## 🔍 How It Works

1. Enter a website URL in the input field.
2. Click the **Analyze URL** button.
3. The application checks the URL for suspicious characteristics.
4. A risk score is calculated.
5. The result and detected warning signs are displayed.

## 📊 Risk Classification

| Risk Score | Classification |
|---|---|
| 0–24 | LOW RISK |
| 25–49 | MEDIUM RISK |
| 50–100 | HIGH RISK |

## 🧪 Sample Test Cases

| Test URL | Expected Result |
|---|---|
| https://www.google.com | 0/100 – LOW RISK |
| http://login-verify-account.example.com | 25/100 – MEDIUM RISK |

## 🎯 Learning Outcomes

- Understanding phishing attacks and URL-based warning signs.
- Practical experience with Python programming.
- Developing a web application using Flask.
- Integrating HTML and CSS with a Python backend.
- Understanding basic cybersecurity detection techniques.
- Using Git and GitHub for project management.

## ⚠️ Disclaimer

This project is developed for educational purposes. It uses rule-based URL analysis and does not guarantee that a website is safe or malicious. It does not visit URLs or check live threat-intelligence databases.

A LOW RISK result does not guarantee website safety.

## 👩‍💻 Developer

**Yalla Rakshitha**

B.Tech – Artificial Intelligence and Machine Learning

## 🔗 GitHub Repository

https://github.com/rakshithayalla10/Phishing-Detection-System

---

⭐ If you find this project useful, consider giving the repository a star!