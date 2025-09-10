from market_services import MarketServices

class FrontendRunner:
    def __init__(self):
        pass

    def run(self):

        market = MarketServices()

        print('\n---------------Register User---------------------')

        print(market.register_user('John',2000,is_seller=False))
        print(market.register_user('Jane',300,is_seller=True))


        print('\n---------------Add Product---------------------')
        print(market.add_product('John', 'Laptop',200, 10))
        print(market.add_product('Jane', 'Laptop',200, 10))
        print(market.add_product('Jane', 'iphone',500, 5))
        print(market.add_product('JohnPaul', 'Laptop',200, 10))


        print('\n---------------Show Product---------------------')

        print(market.view_product())

        print('\n---------------Add to Cart---------------------')

        print(market.add_to_cart('John','Laptop', 5))

        print(market.add_to_cart('Jane','Laptop', 5))
        print(market.add_to_cart('JohnPaul','Laptop', 5))
        print(market.add_to_cart('John','Lap', 5))


        print('\n---------------remove to Cart---------------------')
        print(market.remove_from_cart('John','Laptop', 3))
        print(market.remove_from_cart('Jane','Laptop', 3))

        print('\n---------------view Cart---------------------')
        print(market.view_cart('John'))

        print('\n---------------Checkout---------------------')
        print(market.check_out('John'))

        print('\n---------------Add to wish list---------------------')
        print(market.add_to_wishlist('John', 'iphone'))
        print(market.add_to_wishlist('John', 'iphone'))
        print(market.add_to_wishlist('John', 'iphone'))
        print(market.add_to_wishlist('John', 'iphone'))

        print('\n---------------View wish list---------------------')
        print(market.view_wishlist('John'))

        print('\n---------------move from wishlist to---------------------')
        print(market.move_wishlist_to_cart('John', 'iphone', 1))

        print('\n---------------remove wishlist item---------------------')
        print(market.remove_wishlist('John', 'iphone'))

        
       

      

