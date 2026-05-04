from time import sleep

def test_search_item(close_cookies_popup, products_page):
    products_page.search_item('Dress')
    sleep(3)
    assert 1
# зайти на страницу каждого єлемента (в классе продактс пейдж)
# проверить наличие искаемого слова в карте продукта
# вернуть тру если в каждой карточке найден єлемент
# false  в любом другом случае и вывести айди
