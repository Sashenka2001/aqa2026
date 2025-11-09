import time
from pages.base_page import BasePage
from pages.elements import ManyWebElements


class ProductsPage(BasePage):

    def __init__(self, driver):
        driver.get(self.products_page_url)
        time.sleep(5)
        super().__init__(driver)

    products_page_url = BasePage.URL + "/products"
    add_all_items_to_cart = "//a[@class='add-to-cart']"
    add_first_item_to_cart = "//a[@data-product-id='1']"

    def add_items_to_cart(self):
        if self.add_first_item_to_cart:
            self.item.add_first_item_to_cart.click()
