from selenium.webdriver.common.by import By

CENEO_URL = "https://www.ceneo.pl/?utm_source"

# Click for search input
search_input = (By.ID, "form-head-search-q")

# Selector for price on ceneo
price_value = (By.CSS_SELECTOR, "span.value")
