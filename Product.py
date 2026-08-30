import csv
import os

FILE_PATH = "Data/Product.csv"
HEADER = ["Product_ID", "Name", "Description", "Category", "Price", "Selling_price", "Quantity", "Reorder_threshold", "Supplier_ID"]

class Product:
    __product_id = int(0)
    __name = str("")
    __description = str("")
    __category = str("")
    __price = float(0.0) # cost price
    __selling_price = float(0.0) # selling price
    __quantity = int(0) # current stock
    __reorder_threshold = int(0) # threshold to trigger restock alert
    __supplier_id = int(0)

    def __init__(self, id, name, description, category, price, selling_price, quantity, reorder_threshold, supplier_id):
        self.__product_id = id
        self.__name = name
        self.__description = description
        self.__category = category
        self.__price = price
        self.__selling_price = selling_price
        self.__quantity = quantity
        self.__reorder_threshold = reorder_threshold
        self.__supplier_id = supplier_id
        self.__write_new_entry_into_file()

    def __write_new_entry_into_file(self):
        file_is_empty = not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0
        with open(FILE_PATH, "a", newline="") as file:
            writer = csv.writer(file)
            if file_is_empty:
                writer.writerow(HEADER)
            writer.writerow([self.__product_id, self.__name, self.__description, self.__category,
                            self.__price, self.__selling_price, self.__quantity, 
                            self.__reorder_threshold, self.__supplier_id])

def reduce_quantity(product_id, quantity):
    # Step 1: Read all data and filter out the target record
    updated_rows = []
            
    with open(FILE_PATH, mode="r", newline="") as f:
        read = csv.reader(f)
        # Save the header now
        head = next(read) 
        for row in read:
            # Only keep the row if it does NOT match the record to delete
            if (int(row[0])==product_id):
                updated_rows.append([row[0], row[1], row[2], 
                    row[3], row[4], row[5], 
                    int(row[6])-quantity, row[7], row[8]])
                flag = True
            else:
                updated_rows.append(row)
        if flag == False:
            print("No Data to update!")
            return
            
    # Step 2: Overwrite the CSV file with the remaining rows
    with open(FILE_PATH, mode="w", newline="") as f:
        write = csv.writer(f)
        # Write the header back
        write.writerow(head)
        # Write the remaining filtered records
        write.writerows(updated_rows)

def get_price(product_id):
    file_is_empty = not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0
    with open(FILE_PATH, "r", newline="") as file:
        reader = csv.reader(file)
        if file_is_empty:
            print("No item exists")
            return
        next(reader, None)
        for row in reader:
            if int(row[0]) == product_id:
                return row[4]           

