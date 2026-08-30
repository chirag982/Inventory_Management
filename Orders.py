import csv
import os
import ast
from Product import Product, get_price, reduce_quantity

FILE_PATH = "Data/Orders.csv"
HEADER = ["Order_ID", "Items", "total_amount"]

class Orders:
    __order_id = int(0)
    __Items = {}
    # __date = str("")
    __total_amount = int(0)

    def __init__(self, Items):
        self.__order_id = 1
        # self.__date = date
        self.__Items = Items
        number = 0
        for key, val in self.__Items.items():
            reduce_quantity(key, val)
            number = number + float(get_price(product_id=key))*val
        self.__total_amount = number
        self.__write_new_entry_into_file()

    def __write_new_entry_into_file(self):
                file_is_empty = not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0
                with open(FILE_PATH, "a", newline="") as file:
                    writer = csv.writer(file)
                    if file_is_empty:
                        writer.writerow(HEADER)
                    writer.writerow([self.__order_id, self.__Items, self.__total_amount])

def fetch_all_orders():
    # Check if file exists or is empty before opening
    file_is_empty = (
        not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0
    )

    if file_is_empty:
        print("No item exists")
        return

    with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip the header row: Order_ID,Items,total_amount

        for row in reader:
            # Prevent crashes if an empty row slips into the CSV
            if not row:
                continue

            order_id = row[0]
            raw_string = row[1]
            total_amount = row[2]

            # 1. Convert the plain text string '{0: 3}' into a real Python dictionary
            inner_dict = ast.literal_eval(raw_string)

            # 2. Print the top-level Order information
            print("-" * 40)
            print(f"OrderID: {order_id}")

            # 3. Correctly iterate directly through the dictionary items
            for key, val in inner_dict.items():
                print(f"  ProductID: {key} -> Quantity: {val}")

            print(f"Total Amount: {total_amount}")
        print("-" * 40)