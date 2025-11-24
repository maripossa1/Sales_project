class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def total_value(self):
        return self.price * self.quantity
    
    def __str__(self):
        return f"{self.name}: {self.total_value()}"


if __name__ == "__main__":
    laptop = Product("Laptop", 1000, 3)
    print("produit:")
    print(f"   name: {laptop.name}")
    print(f"   price: {laptop.price}")
    print(f"   quantity: {laptop.quantity}")
    print(f"   total: {laptop.total_value()}")
    print(f"   __str__: {laptop}")
    print()