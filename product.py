
class Product:
    def __init__(self, name, price: float, seller, stock =1):
        self.name = name
        self.price = price
        self.seller = seller
        self.stock = stock

    

    def increase_stock(self, qty):
        self.stock += qty

    def reduce_stock(self, qty):
        if qty <= self.stock:
            self.stock -= qty
            return True
        return False
    

    def __repr__(self):
        return f"{self.name} at (${self.price:,.2f}) | seller {self.seller.username}"