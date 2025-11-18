import csv
import re
from II_logger_with_params import logger

@logger("phonebook_log.log")
def to_group_list(main_list, added_list):
    """
    Ф-я для группировки данных одного человека
    :param main_list: общий список людей
    :param added_list: контакт, который необходимо проверить на содержание в общем списке
    :return: новый список с группированным или добавленным контактом
    """
    result, flag = list(), 0
    for l in main_list:
        if f"{l[0]}{l[1]}" == f"{added_list[0]}{added_list[1]}":
            new_list = [a if a != "" else b for a, b in zip(l, added_list)]
            flag = 1
            result.append(new_list)
        else:
            result.append(l)

    if not flag:
        result.append(added_list)

    return result


# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    reader = csv.reader(f, delimiter=",")
    contacts_list = list(reader)


# TODO 1: выполните пункты 1-3 ДЗ
correct_contact_list = [contacts_list[0]]

for row in contacts_list[1:]:
    # Обработка ФИО
    temp_list = list()
    name_str = (' '.join(row[:3]))
    temp_list += name_str.split(' ')[:3]

    # Добавление организации и должности
    temp_list += row[3:5]

    # Обработка номера телефона

    # pattern = r"(\+7|8)\s?[\s\(]?(\d{3})[\s\)\-]?\s?(\d{3})[\-]?(\d{2})[\s\-]?(\d{2})\s?\(?(доб.)?\s?(\d{4})?\)?"
    # need_pattern = r"+7(\2)\3-\4-\5 \6\7"
    # formated_phone = re.sub(pattern, need_pattern, row[5])
    # temp_list.append(formated_phone.strip())

    phone = row[5]
    phone_pattern = r"(\+7|8)\s?[\s\(]?(\d{3})[\s\)\-]?\s?(\d{3})[\-]?(\d{2})[\s\-]?(\d{2})"
    need_phone_pattern = r"+7(\2)\3-\4-\5"
    phone = re.sub(phone_pattern, need_phone_pattern, phone)

    ext_pattern = r"\s\(?(доб.)?\s?(\d{4})?\)?"
    need_ext_pattern = r" \1\2"
    phone = re.sub(ext_pattern, need_ext_pattern, phone)
    temp_list.append(phone)

    # Добавление email
    temp_list.append(row[6])

    # Проверка только что отформатированного пользователя на наличие такого же в записной книге.
    # При совпадении ИФ происходит группировка всех данных
    correct_contact_list = to_group_list(correct_contact_list, temp_list)


# # TODO 2: сохраните получившиеся данные в другой файл
# Запись файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    writer = csv.writer(f, delimiter=',')
    writer.writerows(correct_contact_list)
