import sys

if len(sys.argv) == 5:
    name = sys.argv[1]
    qty = int(sys.argv[2])
    brand = sys.argv[3]
    price = float(sys.argv[4])

else:
    name = "sanitizer"
    qty = 10
    brand = "Dettol"
    price = 25.0

print("---Inventory Details---")
print("Product Name: ", name)
print("Product Quantity: ", qty)
print("Product Brand: ", brand)
print("Product Price: ", price) 