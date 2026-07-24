# Web Scraper with Proxy & User-Agent Rotation

**Domain:** Python Developer  
**Internship Program:** SoftNexis Internship  

---

## 📌 Project Overview
An automated web scraper built with Python designed to harvest structured data while gracefully handling network errors. It incorporates dynamic User-Agent header rotation, proxy failover mechanisms, exponential backoff retries, and structured parsing.

---

## 🛠️ Technical Features
- **Header & User-Agent Rotation:** Randomizes HTTP request headers using `fake-useragent` to simulate browser traffic.
- **Proxy Failover Mechanics:** Iterates through available HTTP/HTTPS proxy servers with an automatic direct-request fallback when proxies are unresponsive.
- **Exponential Backoff:** Introduces incremental delay intervals between retry attempts to mitigate rate-limiting.
- **HTML Parsing:** Extracts targeted content (quotes, authors, and tags) using `BeautifulSoup`.
- **Structured Storage & Audit Logs:** Outputs extracted records to `data.json` and records detailed operation logs in `scraper.log`.

---

## 🚀 Installation & Usage

1. **Install Dependencies:**
   ```bash
   pip install requests beautifulsoup4 fake-useragent
