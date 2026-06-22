# service/book_service.py

from dao.book_dao import *


def get_books():

    return get_all_books()


def search_books(keyword):

    return search_book(keyword)


def add_new_book(
        name,
        author,
        publisher,
        publish_date,
        price,
        stock,
        category_id
):

    if name.strip() == "":
        return False, "书名不能为空"

    if stock == "":
        stock = 0

    try:
        stock = int(stock)
    except:
        return False, "库存必须是数字"

    try:
        price = float(price)
    except:
        return False, "价格格式错误"

    result = add_book(
        name,
        author,
        publisher,
        publish_date,
        price,
        stock,
        category_id
    )

    if result:
        return True, "添加成功"

    return False, "添加失败"


def modify_book(
        book_id,
        name,
        author,
        publisher,
        publish_date,
        price,
        stock
):

    try:
        price = float(price)
        stock = int(stock)
    except:
        return False, "价格或库存格式错误"

    result = update_book(
        book_id,
        name,
        author,
        publisher,
        publish_date,
        price,
        stock
    )

    if result:
        return True, "修改成功"

    return False, "修改失败"


def remove_book(book_id):

    result = delete_book(book_id)

    if result:
        return True,"删除成功"

    return False,"该图书存在借阅记录，无法删除"