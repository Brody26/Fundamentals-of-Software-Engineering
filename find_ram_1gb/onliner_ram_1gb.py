import requests
from bs4 import BeautifulSoup

st_accept = "text/html"
st_useragent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36'

headers = {
   "Accept": st_accept,
   "User-Agent": st_useragent
}

req = requests.get("https://catalog.onliner.by/dram?dramkit%5B0%5D=ddr4dimm&dramkit%5B1%5D=regddr4dimm&dramkit%5B2%5D=ddr4sodimm&dramkit%5B3%5D=ddr4sodreg&dramkit%5Boperation%5D=union", headers)
src = req.text
print(src)

# soup = BeautifulSoup(src, 'lxml')
# title = soup.find_all("script", type="application/ld+json")
# print(title)
#
# prices = []

#
# for script in title:
#    print(type(script))
