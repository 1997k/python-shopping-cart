🛒 Shopping Cart Management System (Python)

A simple command-line Shopping Cart application built using Python and Object-Oriented Programming (OOP). This project allows users to add products, save cart data to a JSON file, reload the saved cart, and calculate the total purchase amount.

📌 Features
      Add multiple products to a shopping cart
      Input validation for product names and prices
      Save cart data in JSON format
      Load previously saved cart data
      Calculate the total cost of all items
      Object-Oriented Programming (Classes & Objects)
      Clean and readable code structure
🛠️ Technologies Used
      Python 3
      JSON Module
      Object-Oriented Programming (OOP)
📂 Project Structure
Shopping-Cart/
│
├── shopping_cart.py        # Main Python program
├── customer1.txt           # Saved cart data (JSON format)
└── README.md               # Project documentation

🚀 How It Works
      The user enters a product name.
      The user enters the product price.
      The program validates the input.
      Multiple products can be added.
      The cart is saved as a JSON file.
      The saved cart is loaded back into the program.
      The total cart value is calculated and displayed.
▶️ Sample Output
      Enter the Name of Product- Laptop
      Enter the Price of Product- 65000
      
      Do you want to add another? (yes/no)
      yes
      
      Enter the Name of Product- Mouse
      Enter the Price of Product- 800
      
      Do you want to add another? (yes/no)
      no
      
      [
       {'Product Name': 'Laptop', 'Product Price': 65000.0},
       {'Product Name': 'Mouse', 'Product Price': 800.0}
      ]
      
      Total price in your cart - 65800.0
📁 Example JSON File
    [
        {
            "Product Name": "Laptop",
            "Product Price": 65000.0
        },
        {
            "Product Name": "Mouse",
            "Product Price": 800.0
        }
    ]
✅ Input Validation
Product Name
      Cannot be empty
      Allows letters and numbers
      Spaces are allowed between words
Product Price
      Must be a valid number
      Must be greater than zero
🧠 OOP Concepts Demonstrated
      Classes
      Objects
      Constructors (__init__)
      Instance Variables
      Instance Methods
      Encapsulation
      File Handling
      JSON Serialization & Deserialization
📚 Learning Outcomes

      This project helped reinforce:
      
      Python fundamentals
      Object-Oriented Programming
      Working with JSON files
      Exception handling using try and except
      Input validation
      Data persistence
      Writing modular and reusable code

🔮 Possible Future Enhancements
      Delete items from the cart
      Update product prices
      Search products
      Generate itemized bills
      Calculate taxes and discounts
      Store customer information
      Support multiple customer carts
      Create a graphical user interface (GUI)
      Connect to a SQLite or MySQL database


Python | SQL | Power BI | Data Analytics Enthusiast
