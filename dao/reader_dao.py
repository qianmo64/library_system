# dao/reader_dao.py

from db import execute, query


def get_all_readers():

    sql = """
    SELECT *
    FROM reader
    ORDER BY reader_id
    """

    return query(sql)


def add_reader(
        name,
        gender,
        phone,
        address
):

    sql = """
    INSERT INTO reader(
        reader_name,
        gender,
        phone,
        address,
        register_date
    )
    VALUES(
        %s,
        %s,
        %s,
        %s,
        CURDATE()
    )
    """

    return execute(
        sql,
        (
            name,
            gender,
            phone,
            address
        )
    )


def update_reader(
        reader_id,
        name,
        gender,
        phone,
        address
):

    sql = """
    UPDATE reader
    SET
        reader_name=%s,
        gender=%s,
        phone=%s,
        address=%s
    WHERE reader_id=%s
    """

    return execute(
        sql,
        (
            name,
            gender,
            phone,
            address,
            reader_id
        )
    )


def delete_reader(reader_id):

    sql = """
    DELETE FROM reader
    WHERE reader_id=%s
    """

    return execute(
        sql,
        (
            reader_id,
        )
    )