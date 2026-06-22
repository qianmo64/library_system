# dao/borrow_dao.py

from db import execute, query


def add_record(
        reader_id,
        book_id
):

    sql = """
    INSERT INTO borrow_record(
        reader_id,
        book_id,
        borrow_date,
        status
    )
    VALUES(
        %s,
        %s,
        CURDATE(),
        '未归还'
    )
    """

    return execute(
        sql,
        (
            reader_id,
            book_id
        )
    )


def return_book(
        borrow_id
):

    sql = """
    UPDATE borrow_record
    SET
        return_date=CURDATE(),
        status='已归还'
    WHERE borrow_id=%s
    """

    return execute(
        sql,
        (
            borrow_id,
        )
    )


def get_all_records():

    sql = """
    SELECT
        br.borrow_id,
        r.reader_name,
        b.book_name,
        br.borrow_date,
        br.return_date,
        br.status
    FROM borrow_record br
    JOIN reader r
        ON br.reader_id=r.reader_id
    JOIN book b
        ON br.book_id=b.book_id
    ORDER BY br.borrow_id DESC
    """

    return query(sql)


def get_unreturned_records():

    sql = """
    SELECT
        br.borrow_id,
        r.reader_name,
        b.book_name,
        br.borrow_date,
        br.status
    FROM borrow_record br
    JOIN reader r
        ON br.reader_id=r.reader_id
    JOIN book b
        ON br.book_id=b.book_id
    WHERE br.status='未归还'
    """

    return query(sql)