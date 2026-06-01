from sniper import *

def main():
    while True:
        extract_products()
        print_products()
        send_keys_to_search_input_ceneo(ceneo_driver)
        extract_price_from_ceneo(ceneo_driver)
        price_comparison()
        driver.find_element(*page_2).click()
        time.sleep(2.1)
        extract_products()
        print_products()
        send_keys_to_search_input_ceneo(ceneo_driver)
        extract_price_from_ceneo(ceneo_driver)
        driver.find_element(*page_3).click()
        time.sleep(2.1)
        extract_products()
        print_products()
        send_keys_to_search_input_ceneo(ceneo_driver)
        extract_price_from_ceneo(ceneo_driver)
        driver.find_element(*page_1).click()
        time.sleep(2.1)

if __name__ == "__main__":
    main()
    