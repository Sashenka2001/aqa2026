from time import sleep
def test_add_items_to_cart(close_cookies_popup, products_page):
    products_added = products_page.add_items_to_cart(5)
    cart_page_ = products_page.open_card()
    quantity = cart_page_.calculate_cart_items()
    sleep(3)
    assert quantity == 5 == products_added


def test_remove_item_from_cart(close_cookies_popup, products_page):
    products_page.add_items_to_cart(3)
    cart_page_ = products_page.open_card()
    start_quantity = cart_page_.calculate_cart_items()
    cart_page_.remove_item_from_cart(2)
    sleep(3)
    updated_quantity = cart_page_.calculate_cart_items()
    assert start_quantity - 2 == updated_quantity


def test_add_review_for_product(close_cookies_popup, product_page):
    assert product_page.add_review_for_product("Ілля", "lublu@pisun.com", "Пісюни")

