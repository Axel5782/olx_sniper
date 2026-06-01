from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import Ceneo_tracker as ceneo
from selenium.webdriver.common.keys import Keys

import re

options = Options()
options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36")
options.add_argument("--lang=pl-PL")

driver = webdriver.Chrome(options=options)
driver.get("https://www.olx.pl/elektronika/?courier=1&search%5Bfilter_enum_state%5D%5B0%5D=used")

#Ceneo Driver
ceneo_driver = webdriver.Chrome(options=options)
ceneo_driver.get(ceneo.CENEO_URL)

#Accepting cookies from here
accept_cookies = (By.ID, "onetrust-accept-btn-handler")
time.sleep(1)
driver.find_element(*accept_cookies).click()
#to here

#list for name, price
products = []
#list for price on ceneo
price = []

#card this is for each product card on the page and will extract name, price and link
#operating on each card to extract name, price and link and store in products list
#From here
def extract_products():
    #clears list
    products.clear()
    #card this is for each product card on the page and will extract name, price and link to the offer
    cards = driver.find_elements(By.CSS_SELECTOR, 'div[data-cy="l-card"]')

    for card in cards:
        name = card.find_element(By.CSS_SELECTOR, 'h4[data-nx-name="H4"][data-nx-legacy="true"]').text.strip()
        price = card.find_element(By.CSS_SELECTOR, 'button[data-nx-name="UnstyledButton"]').text.strip()
        link = card.find_element(By.CSS_SELECTOR, 'a:has(h4)').get_attribute("href")

        products.append({
        "product1": name,
        "price1": price,
        "link": link
    })
#To here

#printing all the products and their prices for one page
def print_products():
    print(f"{'Product':<70} Price")
    for product in products:
        print(f"{product['product1']:<70} {product['price1']}")


page_1 = (By.XPATH, '//a[@data-nx-name="NexusButton" and normalize-space()="1"]')
page_2 = (By.CSS_SELECTOR, 'a[data-nx-name="NexusButton"][href*="page=2"]')
page_3 = (By.CSS_SELECTOR, 'a[data-nx-name="NexusButton"][href*="page=3"]')

#function to send keys to search input on ceneo of products from olx
def send_keys_to_search_input_ceneo(ceneo_driver):
    for product in products:
        try:
            element = ceneo_driver.find_element(*ceneo.search_input)
            element.clear()
            element.send_keys(product["product1"])
            element.send_keys(Keys.ENTER)
        except:
            print("Cannot find search input on Ceneo.")
            time.sleep(2)
            continue


#function to extract price from ceneo and store in price list
def extract_price_from_ceneo(ceneo_driver):
    price.clear()
    price_elements = ceneo_driver.find_elements(*ceneo.price_value)
    for price_element in price_elements:
        price.append(price_element.text.strip())

#function to parse prices to float for comparison
def parse_price(text):
    match = re.search(r"\d[\d\s,.]*", text)
    if not match:
        return None

    cleaned = match.group(0).replace(" ", "").replace(",", ".")
    return float(cleaned)

#function to compare prices from olx and ceneo and print the difference in percentage
def price_comparison():
    for i in range(min(len(products), len(price))):
        olx_price = parse_price(products[i]["price1"])
        ceneo_price = parse_price(price[i])

        #if there would be error its gonna skip it and continue
        if olx_price is None or ceneo_price is None:
            continue

        difference_percent = ((ceneo_price - olx_price) / ceneo_price) * 100
        print(f"OLX Price: {products[i]['product1']} {olx_price} | Ceneo Price: {ceneo_price} | Cheaper by: {difference_percent:.2f}%")

        #if the price on olx is cheaper by 70% or more print the link to the offer on olx
        if difference_percent >= 70:
            print("CONDITION MET")
            products[i]["link"]
            print(f"Link to offer on OLX: {products[i]['link']}")
