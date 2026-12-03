def add_product(products, product):
    products.append(product)


def find_product(products, product):
    if product in products:
        return True
    else:
        return False
    
products = []

product = input("Enter product name (or 'done' to finish): ")

while product != "done":
    add_product(products, product)
    
product = input("Enter product name (or 'done' to finish): ")


search = input("Enter a product to search for: ")

if find_product(products, search):
    print("Product found.")
else:
    print("Product not found.")
