from bs4 import BeautifulSoup

html = """
<ul id="products">
  <li class="item"><a href="/p/1">Keyboard</a> <span class="price">$29.99</span></li>
  <li class="item"><a href="/p/2">Mouse</a>    <span class="price">$19.99</span></li>
</ul>
"""
soup = BeautifulSoup(html, "html.parser")

# API 1 : find / find_all
items = soup.find_all("li", class_="item")
names = [li.find("a").get_text(strip=True) for li in items]
prices = [li.find("span", class_="price").get_text(strip=True) for li in items]

# API 2 : CSS selectors
names_css  = [a.get_text(strip=True) for a in soup.select("#products li.item a")]
prices_css = [p.get_text(strip=True) for p in soup.select("#products .price")]
# question pourquoi avec names_css on eu besoin de faire li.item et pas avec prices_css ?


# Énoncé : à partir du HTML ci-dessus, construis une liste de dictionnaires :
products = [{"name":name, "price":price} for name, price in zip(names, prices)]
# Résultat attendu :
assert products == [
    {"name": "Keyboard", "price": "$29.99"},
    {"name": "Mouse", "price": "$19.99"},
]
print(products)