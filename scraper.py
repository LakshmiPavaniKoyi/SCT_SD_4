"""
=========================================================
           PRODUCT INFORMATION WEB SCRAPER
=========================================================

Description:
------------
This program scrapes product information from the
'Books to Scrape' practice e-commerce website.

Website:
https://books.toscrape.com/

Extracted Information:
- Product Name
- Price
- Rating
- Availability

The extracted data is stored in a CSV file named
'products.csv'.

Author : Pavani Koyi
Language : Python
Libraries : requests, BeautifulSoup, pandas
=========================================================
"""

import requests
import pandas as pd
from bs4 import BeautifulSoup


# --------------------------------------------------------
# Function to convert rating text into number
# --------------------------------------------------------
def get_rating(star_class):
    """
    Converts rating words into numeric values.

    Example:
        One -> 1
        Two -> 2
    """

    ratings = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    return ratings.get(star_class, 0)


# --------------------------------------------------------
# Function to scrape one page
# --------------------------------------------------------
def scrape_page(url):
    """
    Scrapes product details from a single webpage.

    Parameters:
        url (str)

    Returns:
        list
    """

    product_list = []

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

    except requests.exceptions.RequestException as error:
        print("\n❌ Unable to connect to website.")
        print(error)
        return product_list

    soup = BeautifulSoup(response.text, "html.parser")

    products = soup.find_all("article", class_="product_pod")

    for product in products:

        # Product Name
        name = product.h3.a["title"]

        # Product Price
        price = product.find("p", class_="price_color").text.strip()

        # Product Rating
        rating_class = product.find("p", class_="star-rating")["class"][1]
        rating = get_rating(rating_class)

        # Availability
        availability = (
            product.find("p", class_="instock availability")
            .text.strip()
        )

        product_info = {
            "Product Name": name,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        }

        product_list.append(product_info)

    return product_list


# --------------------------------------------------------
# Main Function
# --------------------------------------------------------
def main():

    print("=" * 60)
    print("        PRODUCT INFORMATION SCRAPER")
    print("=" * 60)

    print("\nConnecting to website...")

    base_url = "https://books.toscrape.com/catalogue/page-{}.html"

    all_products = []

    total_pages = 50

    for page in range(1, total_pages + 1):

        print(f"Scraping Page {page} of {total_pages}...")

        url = base_url.format(page)

        products = scrape_page(url)

        all_products.extend(products)

    print("\nSaving data to CSV...")

    dataframe = pd.DataFrame(all_products)

    dataframe.to_csv("products.csv", index=False)

    print("\n" + "=" * 60)
    print("Scraping Completed Successfully!")
    print("=" * 60)

    print(f"\nTotal Products Collected : {len(all_products)}")
    print("Output File             : products.csv")

    print("\nFirst Five Products:\n")

    print(dataframe.head())

    print("\nThank you for using Product Information Scraper.")


# --------------------------------------------------------
# Program Entry Point
# --------------------------------------------------------
if __name__ == "__main__":
    main()