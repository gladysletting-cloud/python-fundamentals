import logging
import json
# logging configuration of where all the logs are stored.
logging.basicConfig(
    filename = "inventory.log",
    level = logging.INFO,
    format = "%(asctime)s - %(message)s - %(levelname)s"
)
# inventory initialization
inventory = {}
# load existing inventory file so ensure to create your own before executing the program.
try:
    with open("inventory.json", "r") as file:
        inventory = json.load(file)
    logging.info("Inventory file loaded successfully")
except FileNotFoundError:
    print("Inventory file not found!")
    logging.info("Inventory file does not exist!")
except json.JSONDecodeError:
    print("Inventory file is empty or contains invalid json!")
    logging.error("Inventory file is empty or contains invalid json!")
    
    
# Collect user input        
name = str(input("Enter your product name:")).strip()
if not name:
    print("Product name cannot be empty!")

else:
    try:
    
        quantity = int(input("Enter the product quantity:"))
        price = float(input("Enter the product price:"))
        
        # checking if the product being added already exist
        if name not in inventory: 
            # add new product
            inventory[name]= {
                "quantity":quantity,
                "price":price
            }
            print(f"Product {name} added successfully")
            logging.info(f"Product {name} added successfully")
            # save inventory to file.
            with open("inventory.json", "w") as file:
                json.dump(inventory, file, indent=4)
            logging.info("Inventory saved successfully!")
        else:
            print(f"Product {name} already exist!")
            logging.info(f"Product {name} already exist!")
        
    except ValueError:
        print("Product price and quantity should be an integer!")
        logging.error("Product price and quantity should be an integer!")

# show inventory
print(inventory)
        


