
from flask import Flask, render_template, request
import re
import ipaddress
from urllib.parse import urlsplit

app = Flask(__name__)

def analyze_url(url):
    score = 0
    warnings = []

    parsed = urlsplit(url)
    host = parsed.hostname or ""

    if parsed.scheme not in ("http", "https"):
        score += 20
        warnings.append("Invalid or missing URL scheme.")

    if parsed.scheme != "https":
        score += 10
        warnings.append("Website does not use HTTPS.")

    try:
        ipaddress.ip_address(host)
        score += 20
        warnings.append("URL uses an IP address instead of a domain.")
    except ValueError:
        pass

    keywords = ["verify", "login", "account", "bank",
                "password", "secure", "update"]

    found = [word for word in keywords if word in url.lower()]
    if found:
        score += min(5 * len(found), 25)
        warnings.append("Suspicious keywords: " + ", ".join(found))

    shorteners = ["bit.ly", "tinyurl.com", "t.co", "goo.gl"]
    if any(host == s or host.endswith("." + s) for s in shorteners):
        score += 20
        warnings.append("URL uses a known shortening service.")

    if "@" in parsed.netloc:
        score += 20
        warnings.append("URL contains an @ symbol.")

    if len(url) > 100:
        score += 10
        warnings.append("URL is unusually long.")

    score = min(score, 100)

    if score >= 50:
        result = "HIGH RISK"
    elif score >= 25:
        result = "MEDIUM RISK"
    else:
        result = "LOW RISK"

    return score, result, warnings


@app.route("/", methods=["GET", "POST"])
def home():
    score = None
    result = None
    warnings = []
    url = ""

    if request.method == "POST":
        url = request.form.get("url", "").strip()
        if url:
            score, result, warnings = analyze_url(url)

    return render_template(
        "index.html",
        score=score,
        result=result,
        warnings=warnings,
        url=url
    )


if __name__ == "__main__":
    app.run(debug=True)
