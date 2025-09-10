from product import Product
class User:
    def __init__(self, username: str, balance: float = 0.0, is_seller=False):
        self.username = username
        self.balance = balance
        self.is_seller = is_seller
        self.product = [] if is_seller else []
        self.transaction = []
        self.cart = [] if not is_seller else None
        self.wishlist = [] if not is_seller else None


    def add_product(self, name, price, stock=1):
        if not self.is_seller:
            return 'Only Seller\'s are eligible to add product'
        else:
            product = Product(name, price, self, stock)
            self.product.append(product)

            print(f"{self.username} added {stock} | stock of {name} priced at ${price:,.2f}")
            return product
        
    def get_transaction(self):
        if not self.transaction:
            return f"{self.username} you have no transaction at these time"
        else: 
           return "\n".join(
            f"{t[0].strftime('%Y-%m-%d %H:%M:%S')} - {t[1]}" for t in self.transaction)
        
    
    def __repr__(self):
        return f"{self.username} | Balance: {self.balance:,.2f}, | {'Buyer' if self.is_seller == False else 'Seller'}"
    

        
        