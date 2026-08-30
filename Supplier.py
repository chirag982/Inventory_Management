import csv
import os

FILE_PATH = "Data/Supplier.csv"
HEADER = ["Supplier_ID", "Name", "Phone_number", "Email", "Address"]


class Supplier:
    __supplier_id = int(0)
    __name = str("")
    __phone_number = str("")
    __email = str("")
    __address = str("")

    def __init__(self, supplier_id, name, phone_number, email, address):
        self.__supplier_id = supplier_id
        self.__name = name
        self.__phone_number = phone_number
        self.__email = email
        self.__address = address
        self.__write_new_entry_into_file()

    def __write_new_entry_into_file(self):
            file_is_empty = not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0
            with open(FILE_PATH, "a", newline="") as file:
                writer = csv.writer(file)
                if file_is_empty:
                    writer.writerow(HEADER)
                writer.writerow([self.__supplier_id, self.__name, self.__phone_number,
                                self.__email, self.__address])

    # def name_update(self, new_name):
    #     self.__name = new_name

    # def phone_number_update(self, new_phone_number):
    #     self.__phone_number = new_phone_number


def fetch_all():
    file_is_empty = not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0
    with open(FILE_PATH, "r") as file:
        reader = csv.reader(file)
        if file_is_empty:
            return f"The whole file is empty or doesnot exist"
        next(reader, None)
        for row in reader:
            print(f"ID:{row[0]} | Name:{row[1]}")

def fetch_id(id):
    pass