import time
from time import sleep

from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.elements import ManyWebElements


class ProductsPage(BasePage):

    def __init__(self, driver,):
        driver.get(self.products_page_url)
        time.sleep(5)
        super().__init__(driver)

    products_page_url = BasePage.URL + "/products"
    add_all_items_to_cart = "//a[@class='btn btn-default add-to-cart']"
    # add_all_items_to_cart = "//a[@data-product-id='1']"
    add_first_item_to_cart = "//a[@data-product-id='1']"
    close_modal_button = "//button[@class='btn btn-success close-modal btn-block']"
    open_cart_link = "//a[@href='/view_cart']"
    search_field = "//input[@id='search_product']"
    search_button = "//button[@id='submit_search']"

    def add_items_to_cart(self, count):
        add_button = self.items.add_all_items_to_cart
        products_added = 0
        for i in range(count * 2):
            if add_button[i].is_displayed():
                add_button[i].click()
                products_added += 1
                self.item.close_modal_button.click()
                sleep(2)
        return products_added

    def search_item(self, text):
        search_input = self.item.search_field
        search_input.send_keys(text)
        self.item.search_button.click()
        return

    def open_product(self, id):
        #TODO: Добавить тут возвращение карточки продукта по её айди
        return