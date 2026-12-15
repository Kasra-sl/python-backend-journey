import json
from dataclasses import dataclass, asdict
@dataclass
class product:
    id: int 
    title: str
    price: float
    in_stock: bool = True
p1 = product(id=101, title="mechanical keyboard", price=89.99)
p2 = product(id=102, title="Wireless Mouse", price=45.50, in_stock=False)
product_list = [p1, p2]
products_data = [asdict(p) for p in product_list]
file_name = "products.json"
with open(file_name, "w", encoding="utf-8") as f:
    json.dump(products_data, f, indent=4)
print("1. products saved successfully to products.json.")
with open(file_name,"r", encoding="utf-8") as f:
    loaded_raw = json.load(f)
restored_products = [product(**item) for item in loaded_raw]

print("\n2. Restored objects from json:")
for p in restored_products:
    print(f"-[ID: {p.id}] {p.title} | Price: ${p.price} | In stock: {p.in_stock}")
    print(f"Type check: {type(p)}")