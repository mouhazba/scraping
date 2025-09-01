import requests
from bs4 import BeautifulSoup


html ='''<table>
  <tr>
    <td id='flight' >Flight No</td>
    <td>Launch site</td> 
    <td>Payload mass</td>
   </tr>
  <tr> 
    <td>1</td>
    <td><a href='https://en.wikipedia.org/wiki/Florida'>Florida</a></td>
    <td>300 kg</td>
  </tr>
  <tr>
    <td>2</td>
    <td><a href='https://en.wikipedia.org/wiki/Texas'>Texas</a></td>
    <td>94 kg</td>
  </tr>
  <tr>
    <td>3</td>
    <td><a href='https://en.wikipedia.org/wiki/Florida'>Florida<a> </td>
    <td>80 kg</td>
  </tr>
</table>'''
soup = BeautifulSoup(html,'html.parser')

# exercise 1
#find all the <a> tags without the href attribute
# solution 1
tags_no_href = soup.find_all('a', href=False)
print("Tags without href attribute:")
print(f"solution 1: {tags_no_href}")

# solution 2
tags_no_href_2 = [tag for tag in soup.find_all('a') if not tag.has_attr('href')]
print(f"solution 2: {tags_no_href_2}")

# solution 3
tags_no_href_3 = soup.find_all(lambda tag: tag.name == 'a' and not tag.has_attr('href'))
print(f"solution 3: {tags_no_href_3}")

print('\n' + '-'*50 + '\n')


# exercise 2
# Find all the elements that do not contain any links
# solution 1
tags_no_links = soup.find_all(lambda tag: not tag.find('a'))
print("Tags that do not contain any links:")
print(f"solution 1: {tags_no_links}")

# solution 2
tags_no_links_2 = [tag for tag in soup.find_all() if not tag.find('a')]
print(f"solution 2: {tags_no_links_2}")

# solution 3
tags_no_links_3 = soup.find_all(lambda tag: tag.name != 'a' and not tag.find('a'))
print(f"solution 3: {tags_no_links_3}")
print('\n' + '-'*50 + '\n')


# exercise 3
# Using the soup object soup, find the element with the id attribute content set to "flight".
# solution 1
boldest_tag = soup.find(id='flight')
print("Element with id 'flight':")
print(f"solution 1: {boldest_tag}")

# solution 2
boldest_tag_2 = soup.find(lambda tag: tag.has_attr('id') and tag['id'] == 'flight')
print(f"solution 2: {boldest_tag_2}")

print('\n' + '-'*50 + '\n')

# exercise 4
# With string you can search for strings instead of tags, where we find all the elments with Florida:
# solution 1
florida_tags = soup.find_all(string='Florida')
print("Elements with string 'Florida':")
print(f"solution 1: {florida_tags}")

# NB si c'est une page web, penser à faire un .text avant