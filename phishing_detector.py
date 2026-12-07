import re
import ipaddress
from urllib.parse import urlsplit

SUSPICIOUS_WORDS = {
    "login", "verify", "account", "secure", "update",
    "password", "banking", "confirm", "signin", "wallet", "webscr"
}
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "is.gd", "cutt.ly", "shorturl.at"}


def analyze_url(url):
    url = url.strip()
    if not url or any(ch.isspace() for ch in url):
        return None, ["Enter a valid URL."]
    if not re.match(r"^https?://", url, re.I):
        return None, ["URL must start with http:// or https://."]

    try:
        parsed = urlsplit(url)
        host = parsed.hostname
        if not host:
            return None, ["Invalid URL: domain not found."]

        host = host.lower().rstrip(".")
        score, reasons = 0, []

        def flag(points, message):
            nonlocal score
            score += points
            reasons.append(message)

        if parsed.scheme.lower() != "https":
            flag(15, "Website does not use HTTPS.")

        try:
            ipaddress.ip_address(host)
            flag(30, "URL uses an IP address instead of a domain.")
        except ValueError:
            pass

        checked_text = (host + parsed.path + parsed.query).lower()
        found = [word for word in SUSPICIOUS_WORDS if word in checked_text]
        if found:
            flag(min(5 * len(found), 15),
                 "Suspicious keywords: " + ", ".join(found))

        if host in SHORTENERS:
            flag(20, "URL uses a known shortening service.")
        if len(host.split(".")) >= 5:
            flag(10, "URL contains many domain labels.")
        if "@" in parsed.netloc:
            flag(20, "URL contains an @ symbol.")
        if "xn--" in host:
            flag(20, "Domain contains encoded international characters.")
        if len(url) > 100:
            flag(10, "URL is unusually long.")

        score = min(score, 100)
        if score >= 50:
            status = "HIGH RISK - SUSPICIOUS URL"
        elif score >= 25:
            status = "MEDIUM RISK - CHECK CAREFULLY"
        else:
            status = "LOW RISK - NO MAJOR WARNING SIGNS"
        return (score, status, reasons), None
    except ValueError:
        return None, ["Invalid URL format."]


def main():
    print("=" * 50)
    print("       PHISHING DETECTION SYSTEM")
    print("=" * 50)
    while True:
        url = input("\nEnter URL (or type exit): ").strip()
        if url.lower() == "exit":
            print("Thank you for using Phishing Detector!")
            break

        result, error = analyze_url(url)
        if error:
            print("\nERROR:", error[0])
            continue

        score, status, reasons = result
        print("\n---------- ANALYSIS RESULT ----------")
        print("URL:", url)
        print("Risk Score:", str(score) + "/100")
        print("Classification:", status)
        if reasons:
            print("\nDetected Warning Signs:")
            for reason in reasons:
                print("-", reason)
        else:
            print("\nNo major warning signs detected.")
        print("-------------------------------------")


if __name__ == "__main__":
    main()
