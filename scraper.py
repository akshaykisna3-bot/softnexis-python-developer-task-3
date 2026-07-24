import argparse
import json
import logging
import random
import time
import requests
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("scraper.log"),
        logging.StreamHandler()
    ]
)

# Sample List of Free Working Public Proxies
PROXIES = [
    "http://185.199.229.156:7492",
    "http://185.199.228.220:7300",
    "http://185.199.231.45:8382",
    "http://185.199.230.122:7821"
]

def get_random_header() -> dict:
    """Generates a dynamic User-Agent header."""
    try:
        ua = UserAgent()
        user_agent = ua.random
    except Exception:
        user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    
    return {"User-Agent": user_agent}

def fetch_page_with_retry(url: str, max_retries: int = 3) -> str:
    """Fetches web page content with proxy rotation and exponential backoff retries."""
    for attempt in range(1, max_retries + 1):
        proxy = random.choice(PROXIES)
        headers = get_random_header()
        
        logging.info(f"Attempt {attempt}/{max_retries} | Proxy: {proxy} | URL: {url}")
        
        try:
            # We set a lower timeout for public proxies; fallback to direct fetch if proxy fails
            response = requests.get(
                url,
                headers=headers,
                proxies={"http": proxy, "https": proxy},
                timeout=5
            )
            
            if response.status_code == 200:
                logging.info(" Successfully fetched page content!")
                return response.text
            else:
                logging.warning(f" Received status code: {response.status_code}")
                
        except requests.RequestException as e:
            logging.warning(f" Request failed using proxy {proxy}: {e}")
        
        # Fallback direct request without proxy if proxies fail
        if attempt == max_retries:
            logging.info(" Falling back to direct HTTP request...")
            try:
                res = requests.get(url, headers=headers, timeout=10)
                if res.status_code == 200:
                    return res.text
            except Exception as ex:
                logging.error(f" Direct request failed: {ex}")

        # Exponential backoff delay
        sleep_time = 2 ** attempt
        logging.info(f" Waiting {sleep_time} seconds before retrying...")
        time.sleep(sleep_time)

    return ""

def parse_quotes(html: str) -> list:
    """Parses quotes and authors from quotes.toscrape.com."""
    soup = BeautifulSoup(html, "html.parser")
    results = []
    
    quote_elements = soup.find_all("div", class_="quote")
    for elem in quote_elements:
        text = elem.find("span", class_="text").get_text(strip=True)
        author = elem.find("small", class_="author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in elem.find_all("a", class_="tag")]
        
        results.append({
            "quote": text,
            "author": author,
            "tags": tags
        })
        
    return results

def main():
    parser = argparse.ArgumentParser(description="Web Scraper with Proxy & User-Agent Rotation")
    parser.add_argument(
        "--url",
        default="http://quotes.toscrape.com/",
        help="Target URL to scrape"
    )
    parser.add_argument(
        "--output",
        default="data.json",
        help="JSON file path to save extracted data"
    )
    args = parser.parse_args()

    logging.info(f"Starting Scraper on Target: {args.url}")
    html_content = fetch_page_with_retry(args.url)
    
    if not html_content:
        logging.error("Failed to retrieve content after multiple retries.")
        return

    data = parse_quotes(html_content)
    logging.info(f" Extracted {len(data)} items.")

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        
    logging.info(f" Data saved successfully to '{args.output}'.")

if __name__ == "__main__":
    main()