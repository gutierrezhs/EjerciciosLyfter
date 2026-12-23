class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        if not self.products:
            self.products.append(product)
        else:
            for item in self.products:
                if item.name == product.name:
                    item.stock += product.stock
                    return

            self.products.append(product)

        

    def get_product_list(self):
        for product in self.products:
            print("-"*40)
            print(f"Name: {product.name}")
            print(f"Price: {product.price}")
            print(f"Amount: {product.stock}")
            print("-"*40)

    def get_calculate_total_value(self):
        total_value = 0
        for product in self.products:
            total_value += product.price*product.stock

        return f"The total value of the inventory: {total_value}"

         

product1 = Product("Mouse", 5000, 1)
product2 = Product("Monitor", 8000, 1)
product3 = Product("Teclado", 400, 1)
product4 = Product("Mouse", 5000, 1)
product5 = Product("Monitor", 8000, 1)
product6 = Product("Teclado", 400, 1)


inventory = Inventory()

inventory.add_product(product1)

inventory.add_product(product2)
inventory.add_product(product3)
inventory.add_product(product4)
inventory.add_product(product5)
inventory.add_product(product6)


inventory.get_product_list()


print(inventory.get_calculate_total_value())



