import requests
from bs4 import BeautifulSoup
'''
Beautiful Soup Object
Tag
Children, Parents, and Siblings
HTML Attributes
Navigable String
Filter
find All
find
HTML Attributes
Navigable String

'''

sep = '\n' + '-'*50 + '\n'
html="<!DOCTYPE html><html><head><title>Page Title</title></head><body><h3><b id='boldest'>Lebron James</b></h3><p> Salary: $ 92,000,000 </p><h3> Stephen Curry</h3><p> Salary: $85,000, 000 </p><h3> Kevin Durant </h3><p> Salary: $73,200, 000</p></body></html>"
soup = BeautifulSoup(html,'html.parser')
print(soup.prettify())
print
print(soup.title)
print(soup.title.name)
print(soup.h3)
print(sep)
print(soup.h3.b)
print(soup.h3.b['id'])
print(soup.h3.b.attrs)
print(soup.h3.b.attrs.keys())
print(soup.h3.b.attrs.values())
print(soup.h3.next_sibling.next_sibling)
print(sep)
# tag.find_all(name, attrs, recursive, string, limit, **kwargs)
print(soup.find_all('h3'))
print(soup.find_all('h3')[0])
print(soup.find_all('h3')[0].get_text())
print(soup.find_all('h3')[1].get_text())
print(soup.find_all('h3')[2].get_text())

# list_input= x.find_all(name=["tr", "td"])
# table_bs.find_all(href=True) trouver toutes les hyperliens non vides
