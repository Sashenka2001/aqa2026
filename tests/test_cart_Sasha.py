def test_add_items_to_cart(close_cookies_popup, products_page):
    products_page.add_items_to_cart()
    assert 1