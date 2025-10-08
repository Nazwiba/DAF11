import requests
from bs4 import BeautifulSoup
import pandas as pd

'''with open("new.html", "r") as f:
    doc = BeautifulSoup(f, "html.parser")

#print(doc)

tag = doc.h4
print(tag.string)'''
url = "https://www.flipkart.com/televisions/pr?sid=ckf%2Cczl&p%5B%5D=facets.brand%255B%255D%3DRealme&otracker=nmenu_sub_TVs%20%26%20Appliances_0_realme"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
name = soup.find_all("div", class_ = "KzDlHZ")
price = soup.find_all("div", class_ = "cN1yYO")
productName = [i.text.strip() for i in name]
productPrize = [i.text.strip() for i in price]
data = list(zip(productName, productPrize))


df = pd.DataFrame(data, columns= ["ProductName", "ProductPrize"])
print(df)
df.to_csv("flip.csv", index = False) 


