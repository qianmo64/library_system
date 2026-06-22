# service/reader_service.py

from dao.reader_dao import *


def get_readers():

    return get_all_readers()


def add_new_reader(
        name,
        gender,
        phone,
        address
):

    if name.strip() == "":
        return False, "姓名不能为空"

    result = add_reader(
        name,
        gender,
        phone,
        address
    )

    if result:
        return True, "添加成功"

    return False, "添加失败"


def modify_reader(
        reader_id,
        name,
        gender,
        phone,
        address
):

    result = update_reader(
        reader_id,
        name,
        gender,
        phone,
        address
    )

    if result:
        return True, "修改成功"

    return False, "修改失败"


def remove_reader(reader_id):

    result = delete_reader(reader_id)

    if result:
        return True, "删除成功"

    return False, "删除失败"