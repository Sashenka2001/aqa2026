import time
from time import sleep

from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductPage(BasePage):

    def __init__(self, driver, search_text):
        driver.get(self.product_page_url)
        time.sleep(5)
        super().__init__(driver)
        self.search_by_text = f"//div[contains(@class, 'product-details')]//*[contains(text(),'{search_text}')]"

    product_page_url = BasePage.URL + "/product_details/1"
    name_field = '//input[@id="name"]'
    email_address_field = '//input[@id="email"]'
    review_field = '//textarea[@id="review"]'
    submit_button = "//button[@id='button-review']"
    success_message = "//div[@class='alert-success alert']"

    def add_review_for_product(self, name_val, email_val, review_val):
        name_field = self.item.name_field
        name_field.send_keys(name_val)
        email_address_field = self.item.email_address_field
        email_address_field.send_keys(email_val)
        review_field = self.item.review_field
        review_field.send_keys(review_val)
        self.item.submit_button.click()
        sleep(1)
        return self.item.success_message.is_visible()
    def search_by_text (self, name_val, email_val, review_val):
        name_field = self.item.name_field

