import json
import requests
from bs4 import BeautifulSoup

st_accept = "text/html"
st_useragent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36'

headers = {
   "Accept": st_accept,
   "User-Agent": st_useragent
}

req = requests.get("https://catalog.onliner.by/dram?dramkit%5B0%5D=ddr4dimm&dramkit%5B1%5D=regddr4dimm&dramkit%5B2%5D=ddr4sodimm&dramkit%5B3%5D=ddr4sodreg&dramkit%5Boperation%5D=union", headers=headers)
src = req.text

soup = BeautifulSoup(src, 'lxml')
title = soup.find_all("script", type="application/ld+json")
script = json.loads(title[0].text)
for item in range(len(script["itemListElement"])):
   if '8GB' in script["itemListElement"][item]['item']['name'] or '8ГБ' in script["itemListElement"][item]['item']['name']:
      print(f'{script["itemListElement"][item]['item']['name']}  {script["itemListElement"][item]['item']['offers']['price']}')

prices = []
