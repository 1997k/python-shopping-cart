# But one thing — where is your function defined? 
# It's AFTER the main code. In Python, functions should always be defined BEFORE they are called.
import json
class Shopping:
    def __init__(self):
        self.cart = []
    def save_cart(self,pathname):
        with open(pathname,"w") as f:
            #f.write(f"{self.cart}") #test file
            #json.dump(self.cart, f) #json file
            json.dump(self.cart, f, indent=4)
    #now since you are using the json method to store the data into file so you need an opetion to load/printalso
    def load_cart(self, pathname):
        with open(pathname,"r") as f:
            self.cart= json.load(f)
            #print(self.cart) --this print the json file in method

    def calculate_total(self):
        total =0
        for price in self.cart:
            total += price['Product Price']
        print(f"Total price in your cart-{total}") 

    def collect_items(self):
        #cart = []
        while True:
            while True:
                #InPython,try/except does not catch empty strings or spaces because entering an empty string is not a crash-level error.
                product_name = str(input("Enter the Name of Product-")).strip()#.replace(" ", "") 
                #stip is for checking space, empty and
                #replace is for taking two names with speace
                if product_name == "":# or not product_name.isalpha():
                    print("Name can not be empty. Try again with proper product name.")
                    #print("Name can not be empty.Product name must contain letters only. Try again with proper product name.")
                elif not product_name.replace(" ", "").isalnum():
                    print("Product name must contain letters only")
                else:
                    #print("Good to Go!")
                    break
            while True:
                try:
                    product_price = float(input("Enter the Price of Product-"))
                    if product_price<=0:
                        print("Invalid Price. Try again!")
                    else:
                        break
                except ValueError as exp:
                    print(f"Invalid Input-{exp}")
            product_detail={"Product Name":product_name,"Product Price":product_price}
            self.cart.append(product_detail)
            user_input = input("Do you want to add another? (yes/no)")
            #if ((user_input).upper()=='yes'.upper()): or
            if ((user_input).upper().startswith('Y')):
                continue
            else:
                break
        #return cart
cart = Shopping()
cart.collect_items()
cart.save_cart("customer1.txt")
cart.load_cart("customer1.txt")
print(cart.cart) #this to print the json file in outside method
cart.calculate_total()
# cart.load_cart("customer1.txt")
# print(cart.cart) #this to print the json file in outside method
# cart2 = Shopping()
# cart2.collect_items()
# cart2.save_cart("customer2.txt")
# cart2.calculate_total()

#Functions organise actions. Classes organise data + actions together as one unit.
# Data: cart items, product names, prices
# Actions: add item, save, calculate total
#A class makes sense when you might need multiple instances of the same thing. 
# Like multiple carts — maybe one for each customer.
