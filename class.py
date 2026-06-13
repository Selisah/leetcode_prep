import math

"""
Write a class called Investment with fields called principal and interest. The constructor should set the values of those fields. There should be a method called value_after that returns the value of the investment after n years. The formula for this is p(1 + i)^n, where p is the principal, and i is the interest rate. It should also use the special method __str__ so that
printing the object will result in something like below:
Principal - $1000.00, Interest rate - 5.12%

"""
class Investment:
    def __init__(self, principal, interest):
        self.principal = principal
        self.interest = interest
        
    def value_after(self, n):
        value = self.principal * (1 + (self.interest / 100)) ** n
        return round(value, 2)     
    
    def __str__(self):
        return f'Principal - ${self.principal:,.2f}, Interest rate - {self.interest}%'

invest = Investment(1000, 5.12)
# print(invest)


"""
Write a class called Product. The class should have fields called name, amount, and price, holding the product’s name, the number of items of that product in stock, and the regular price of the product. There should be a method get_price that receives the number of
items to be bought and returns a the cost of buying that many items, where the regular price is charged for orders of less than 10 items, a 10% discount is applied for orders of between 10 and 99 items, and a 20% discount is applied for orders of 100 or more items. There should
also be a method called make_purchase that receives the number of items to be bought and decreases amount by that much
"""

class Product:
    def __init__(self, name, amount, price):
        self.name = name
        self.amount = amount
        self.price = price
        
    def get_price(self, quantity):
        print(f'quantity: {quantity}, price: {self.price}')
        total_price = quantity * self.price
        print(f'total price: {total_price}')
        if quantity < 10:
           discount = 0
        elif quantity < 100:
            discount = float(total_price) * 0.10
        else:
            discount = float(total_price) * 0.20
        print(f'dicount: {discount}')
        total = float(total_price) - discount
        
        return total
    
    def make_purchase(self, items):
        if items > self.amount:
            print('Quantity Exceeded. Quantity Available :',end = '')
        else:
            self.amount -= items
            print("Purchase Completed", end = '')
        print(self.amount)
        return 

merchandise = Product("Book", 100, 10)
print(merchandise.get_price(10))
