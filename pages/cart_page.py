import time

from pages.base_page import BasePage
from pages.elements import ManyWebElements


class CartPage(BasePage):

    def __init__(self, driver):
        driver.get(self.cart_page_url)
        time.sleep(5)
        super().__init__(driver)
    cart_page_url = BasePage.URL + "/view_cart"
    redirection_link_for_adding_items = "//a[@href='/products']"
    remove_item_from_cart_button = "//a[@class='cart_quantity_delete']"
    proceed_to_checkout_button = "//a[@class='check_out']"
    cart_items = "//td[@class='cart_quantity']/button"

    def calculate_cart_items(self):
        cart_items = self.items.cart_items
        quantity = 0
        for cart_item in cart_items:
            quantity = quantity + int(cart_item.text)
        return quantity

    def remove_item_from_cart(self, count):
        delete_buttons = self.items.remove_item_from_cart_button
        # delete_buttons[0].click()
        for i in range(0, count):
            if delete_buttons[i].is_displayed():
                delete_buttons[i].click()
