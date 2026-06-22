# dao/book_dao.py

from db import execute, query, query_one


def get_all_books():

    sql = """
    SELECT *
    FROM book
    ORDER BY book_id
    """

    return query(sql)


def get_book_by_id(book_id):

    sql = """
    SELECT *
    FROM book
    WHERE book_id=%s
    """

    return query_one(sql, (book_id,))


def search_book(keyword):

    sql = """
    SELECT *
    FROM book
    WHERE book_name LIKE %s
    """

    return query(
        sql,
        (
            "%" + keyword + "%",
        )
    )


def add_book(
        name,
        author,
        publisher,
        publish_date,
        price,
        stock,
        category_id
):

    sql = """
    INSERT INTO book(
        book_name,
        author,
        publisher,
        publish_date,
        price,
        stock,
        category_id
    )
    VALUES(%s,%s,%s,%s,%s,%s,%s)
    """

    return execute(
        sql,
        (
            name,
            author,
            publisher,
            publish_date,
            price,
            stock,
            category_id
        )
    )


def update_book(
        book_id,
        name,
        author,
        publisher,
        publish_date,
        price,
        stock
):

    sql = """
    UPDATE book
    SET
        book_name=%s,
        author=%s,
        publisher=%s,
        publish_date=%s,
        price=%s,
        stock=%s
    WHERE book_id=%s
    """

    return execute(
        sql,
        (
            name,
            author,
            publisher,
            publish_date,
            price,
            stock,
            book_id
        )
    )


def delete_book(book_id):

    check_sql = """
    SELECT *
    FROM borrow_record
    WHERE book_id=%s
    """

    records = query(
        check_sql,
        (book_id,)
    )

    if records:
        return False

    sql = """
    DELETE FROM book
    WHERE book_id=%s
    """

    return execute(
        sql,
        (book_id,)
    )