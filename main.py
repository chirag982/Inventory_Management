from Product import Product
from Supplier import Supplier, fetch_all
from Orders import Orders, fetch_all_orders

# product = Product(id=0, name="Laptop", description="Handy device", category="Electronics", price=50000.00, selling_price=80000.00, quantity=5, reorder_threshold=1, supplier_id=1)
# Supplier = Supplier(supplier_id=1, name="chirag", phone_number="+91-9855117982", email="chirag@gmail.com", address="Pathankot")  
# product = Product(id=1, name="Phone", description="Handy device", category="Electronics", price=30000.00, selling_price=50000.00, quantity=10, reorder_threshold=1, supplier_id=1)

order = Orders({0:3, 1:6})

# fetch_all_orders()

# print("Inventory Management System")