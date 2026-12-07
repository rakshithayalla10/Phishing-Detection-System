# Phishing Detection System Using Python

## About
A beginner-friendly, rule-based cybersecurity project that examines URL
characteristics and reports potential warning signs.

## Features
- URL format validation and HTTPS check
- IP-address hostname detection
- Suspicious keyword detection
- Known URL-shortener detection
- Domain-label count, @ symbol, punycode and URL-length checks
- Heuristic risk score and classification

## Requirements
- Python 3.8 or later
- Visual Studio Code (recommended)
- No third-party Python packages required

## Run on Windows
1. Extract this ZIP file.
2. Open the `Phishing_Detection_System` folder in VS Code.
3. Open Terminal -> New Terminal.
4. Run `python phishing_detector.py`.
5. Enter a URL beginning with `http://` or `https://`.
6. Type `exit` to close the program.

## Safe test examples
These are analyzed offline; the program does not visit them:
- `https://example.com`
- `http://secure-login-example.com/verify-account`
- `http://192.0.2.10/login`

## How it works
Each detected characteristic adds points, capped at 100:
- 0-24: Low risk
- 25-49: Medium risk
- 50-100: High risk

## Limitations
This is an educational, rule-based demonstration, not a machine-learning model
or a website reputation service. A low score does not prove a website is safe,
and a high score does not prove it is malicious. The program does not open URLs,
download content, or contact external services.

## Author
Yalla Rakshitha
