import json
import time
import requests
from bs4 import BeautifulSoup

URL = "https://catalog.onliner.by/dram"
HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
}


def fetch_page(page):
    params = {
        "dramkit[0]": "ddr4dimm",
        "dramkit[1]": "regddr4dimm",
        "dramkit[2]": "ddr4sodimm",
        "dramkit[3]": "ddr4sodreg",
        "dramkit[operation]": "union",
        "page": page,
    }
    try:
        resp = requests.get(URL, params=params, headers=HEADERS, timeout=15)
        resp.raise_for_status()
        return resp.text
    except requests.RequestException as exc:
        print(f"[!] Ошибка на странице {page}: {exc}")
        return None


def parse_items(html):
    soup = BeautifulSoup(html, "lxml")
    found = []

    for script_tag in soup.find_all("script", type="application/ld+json"):
        if not script_tag.string:
            continue
        try:
            data = json.loads(script_tag.string)
        except json.JSONDecodeError:
            continue

        elements = data.get("itemListElement")
        if not isinstance(elements, list):
            continue

        for entry in elements:
            item = entry.get("item") if isinstance(entry, dict) else None
            if not isinstance(item, dict):
                continue

            desc = str(item.get("description") or "")
            name = str(item.get("name") or "Без названия")
            offers = item.get("offers") if isinstance(item.get("offers"), dict) else {}
            url = str(offers.get("url") or "Нет ссылки")

            if "DDR4" in desc and "1 ГБ" in desc:
                found.append(f"{name}: {url}")

    return found


def main():
    results = []
    for page in range(1, 206):
        print(f"Номер страницы: {page}")
        html = fetch_page(page)
        if not html:
            continue

        items = parse_items(html)
        if not items and page > 1:
            pass

        results.extend(items)
        time.sleep(0.5)

    print(results)

main()