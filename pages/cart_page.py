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

    # def click_redirection_link(self):
    #     if self.item.redirection_link_for_adding_items.is_visible():
    #         self.item.redirection_link_for_adding_items.click()

    def remove_item_from_cart(self):
        one_button = self.item.remove_item_from_cart_button
    def remove_items_from_cart(self):
        many_buttons = self.items.remove_item_from_cart_button

