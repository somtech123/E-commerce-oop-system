from user import User
from datetime import datetime

class MarketServices:

    def __init__(self):
        self.users = {}
        self.product = []

    #--------------------Register user-----------------------------------
    def register_user(self, username, balance= 0.0, is_seller = False):
        if username in self.users:
            return "These username already exist"
        
        user = User(username,balance, is_seller)
        self.users[username] = user
        return f"{username} successfully registered as {'Buyer' if is_seller == False else 'Seller'}"
    
    #-------------------Add Product------------------------------------

    def add_product(self, username, product_name, price, stock= 1):
        user = self.users.get(username)
        if not user:
            return "Username not found you cannot add product"
        elif user.is_seller == False:
            return "Only seller's can add product"
        
        product = user.add_product(product_name, price, stock)

        if isinstance(product, str):   #check for error
            return product
        
        self.product.append(product)
        return product
    

    #----------------------Show Product----------------------------------

    def view_product(self):
        available = [p for p in self.product if p.stock > 0]
        if not available:
            return "No product available currently"
        return "\n".join(str(p) for p in available)
    

    #------------------------Add to cart-----------------------------

    def add_to_cart(self, buyer_name, product_name, qty):
        buyer = self.users.get(buyer_name)
        if not buyer: 
            return "Buyer not found"
        elif buyer.is_seller == True:
            return "Sorry, only Buyer's can add product to cart"
        
        for product in self.product:
            if product.name.lower() == product_name.lower() and product.stock >= qty:

                buyer.cart.append((product, qty))
                return f'Added {product_name} x {qty} to {buyer.username} cart\s'
        
        return f'Product not found or insufficient stock'
    
#--------------------------------Remove item from cart----------------------------
    
    def remove_from_cart(self, buyer_name, product_name, qty=1):
        buyer = self.users.get(buyer_name)
        if not buyer or buyer.is_seller:
            return 'Only buyer\'s can use cart\s'
        
        for i, (product, cart_qty) in enumerate(buyer.cart):
            if product.name.lower() == product_name.lower():
                if qty >= cart_qty:
                    buyer.cart.pop(i) #remove entire item
                    return f"Removed {cart_qty} x {product_name} from {buyer.username}'s cart."
                else:
                    buyer.cart[i] = (product, cart_qty - qty) #reduce
                    return f"Removed {qty} x {product_name} remaining item is  {cart_qty - qty}."
        return "item not found in cart."
    

    #--------------------------View Cart------------------------------

    def view_cart(self, buyer_name):
        buyer = self.users.get(buyer_name)
        if not buyer or buyer.is_seller:
            return 'Only buyer\'s can view cart\s'
        
        if not buyer.cart: 
            return "Your cart is empty"
        
        lines, total = [], 0

        for product, qty in buyer.cart:
            subtotal = product.price * qty

            total += subtotal
            lines.append(f'{qty} x {product.name} (${product.price:,.2f} each) = ${subtotal:,.2f}')
            lines.append(f'Total: {total:,.2f}')
        
        return "\n".join(lines)
    

     #--------------------------Checkout------------------------------

    def check_out(self, buyer_name):
        buyer = self.users.get(buyer_name)
        if not buyer: return "Buyer not found"
        if buyer.is_seller: return "Only buyer's can check out product"
        if not buyer.cart: return "Your cart is empty"

        total_cost = sum(product.price * qty for product, qty in buyer.cart)

        if buyer.balance < total_cost:
            return f"You don't have enough balance to proceed, Total: ${total_cost:,.2f} and your available balance: ${buyer.balance:,.2f}"
        
        for product, qty in buyer.cart:
            if product.stock < qty:
                return f'Not enough stock for {product.name}'
            else:
                total_price = product.price * qty
                product.reduce_stock(qty)

                buyer.balance -= total_price
                product.seller.balance += total_price

                transaction =  f'{buyer.username} bought {qty} x {product.name} at ${total_price:,.2f} price'
                buyer.transaction.append((datetime.now(), transaction))
                product.seller.transaction.append((datetime.now(), transaction))
        buyer.cart.clear()
        return f"Checkout successful! Total spent: ${total_cost:,.2f}, Remaining balance: ${buyer.balance:.2f}"
    

    #--------------------------Add Wishlist------------------------------

    
    def add_to_wishlist(self, buyer_name, product_name):
        buyer = self.users.get(buyer_name)
        if not buyer or buyer.is_seller: return "Only buyer's can use wishlists"
            
        for product in self.product:
            if product.name.lower() == product_name.lower():
                buyer.wishlist.append(product)
                return f"{product.name} added to wishlist"
        return 'Product not found'
    

    #--------------------------View Wishlist------------------------------

    def view_wishlist(self, buyer_name):
        buyer = self.users.get(buyer_name)
        if not buyer or buyer.is_seller: return "Only Buyer's can add to wishlist"
        if not buyer.wishlist: return "Wishlist is empty"
        
        return "\n".join(f"{p.name} (${p.price:,.2f})" for p in buyer.wishlist)
    

    #--------------------------Move wishist to cart------------------------------
    

    def move_wishlist_to_cart(self, buyer_name, product_name, qty=1):
        buyer = self.users.get(buyer_name)
        if not buyer or buyer.is_seller: return "Only Buyer's can add to wishlist"
        if not buyer.wishlist: return "Wishlist is empty"

        for i, product in enumerate(buyer.wishlist):
            if product.name.lower() == product_name.lower():
                if product.stock >= qty:
                    buyer.cart.append((product, i))
                    buyer.wishlist.pop(i)
                 
                    return f"Moved {product.name} x {qty} from wishlist to cart"
                return "Not enough stock to move to cart"
        return "Product not found in wishlist"


#--------------------------clear Wishlist------------------------------

    def remove_wishlist(self, buyer_name, product_name):
        buyer = self.users.get(buyer_name)
        if not buyer or buyer.is_seller: return "Only Buyer's can add to wishlist"
        if not buyer.wishlist: return "Wishlist is empty"

        for i, product in enumerate(buyer.wishlist):
            if product.name.lower() == product_name.lower():
                buyer.wishlist.pop(i)
                return f'Removed {product.name} from wishlist'
            return 'Product not found in wishlist'
        return 'none'
        




                
        


