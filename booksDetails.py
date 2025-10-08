import requests
from bs4 import BeautifulSoup
import csv

url = "https://books.toscrape.com/catalogue/page-{}.html"
booksDetails = []
def scrape_page(page_url):
    response = requests.get(page_url)
    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_ = "product_pod")

    for book in books:
        bookTitle = book.h3.a['title']
        price = book.find('p', class_ = "price_color").text
        rating = book.p["class"][1]
        availability = book.find("p",class_ ="instock availability").text.strip()

        book_link = book.h3.a["href"]
        book_url = "https://books.toscrape.com/catalogue/" + book_link
        book_page = requests.get(book_url)
        book_soup = BeautifulSoup(book_page.text,"html.parser")

        genre = book_soup.find("ul", class_ = "breadcrumb").find_all("a")[2].text
        booksDetails.append([bookTitle,price,rating,availability,genre])

for page in range(1,51):
    print(f"Scarpping page {page}...")
    page_url = url.format(page)
    scrape_page(page_url)
with open("booksDetails.csv", "w", newline= "", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title","Price","Rating","Availability","Genre"])
    writer.writerows(booksDetails)
print("Data scrapping completed!saved as booksDetails.csv")