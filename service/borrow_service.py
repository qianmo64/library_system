# service/borrow_service.py

from dao.borrow_dao import *
from dao.book_dao import *
from db import execute


def borrow_book(
        reader_id,
        book_id
):

    book = get_book_by_id(book_id)

    if not book:
        return False, "图书不存在"

    stock = int(book[6])

    if stock <= 0:
        return False, "库存不足"

    result = add_record(
        reader_id,
        book_id
    )

    if not result:
        return False, "借阅失败"

    sql = """
    UPDATE book
    SET stock=stock-1
    WHERE book_id=%s
    """

    execute(
        sql,
        (
            book_id,
        )
    )

    return True, "借阅成功"


def return_book_service(
        borrow_id,
        book_id
):

    result = return_book(
        borrow_id
    )

    if not result:
        return False, "归还失败"

    sql = """
    UPDATE book
    SET stock=stock+1
    WHERE book_id=%s
    """

    execute(
        sql,
        (
            book_id,
        )
    )

    return True, "归还成功"


def get_records():

    return get_all_records()


def get_unreturned():

    return get_unreturned_records()