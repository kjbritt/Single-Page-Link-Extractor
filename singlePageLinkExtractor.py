import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import csv

def extract_links(url):
    #Extract all valid links from web page provided
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    links = set()

    for tag in soup.find_all("a", href=True):
        href = tag.get("href")
        full_url = urljoin(url, href)

        #Only keeps http/https links
        parsed = urlparse(full_url)
        if parsed.scheme in ("http", "https"):
            links.add(full_url)

    return list(links)

def get_status_codes(urls):
    #Returns a dictionary of URLs mapped to HTTP status codes
    results = {}

    for url in urls:
        try:
            response = requests.get(url, timeout=10)
            results[url] = response.status_code
        except requests.RequestException:
            #Network error, timeout, invalid URL, etc.
            results[url] = "ERROR"

    return results

def write_csv(data, filename="link_status_codes.csv"):
    #Writes URL and status code to a CSV file
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for url, status in data.items():
            writer.writerow([url, status])

def main():
    start_url = input("Enter a URL: ").strip()

    print("Extracting links...")
    links = extract_links(start_url)

    print(f"Found {len(links)} links. Checking status codes...")
    status_codes = get_status_codes(links)

    write_csv(status_codes)

    print("CSV file created: link_status_codes.csv")

if __name__ == "__main__":
    main()
