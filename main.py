MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "profit": 0,
}

def print_report():
    print(f"Water: {resources["water"]}ml")
    print(f"Milk: {resources["milk"]}ml")
    print(f"Coffee: {resources["coffee"]}g")
    print(f"Money: ${resources["profit"]}")

# Check if resources are sufficient when a user chooses a drink
def check_resources(drink):
    for item, amount in MENU[drink]["ingredients"].items():
        if resources[item] <= amount:
            print(f"Not enough {item}.")
            return False
    return True

def process_coins():
    print("Please insert coins.")
    quarters = int(input("How many quarters?: ")) * 0.25
    dimes = int(input("How many dimes?: ")) * 0.10
    nickles = int(input("How many nickles?: ")) * 0.05
    pennies = int(input("How many quarters?: ")) * 0.25
    return round(quarters + dimes + nickles + pennies)

def handle_transaction(payment, drink):
    cost = MENU[drink]["cost"]
    if payment < cost:
        print("Sorry, that's not enough money. You have been refunded.")
        return False
    else:
        change = round(payment - cost, 2)
        if change > 0:
            print(f"Here is ${change} in change.")
        resources["profit"] += cost
        return True

def make_coffee(drink):
    for item, amount in MENU[drink]["ingredients"].items():
        resources[item] -= amount
    print(f"Here is your {drink}. Enjoy!")

def coffee_machine():
    coffee_machine_on = True
    while coffee_machine_on:

        # Prompt a user for what type of coffee they would like
        user_input = input("What would you like? (espresso/latte/cappuccino): ").lower()

        # Turn off the coffee machine by entering "off" to the prompt
        if user_input == "off":
            coffee_machine_on = False
            print("Coffee machine shutting down.")

        # Print a report that shows current resource values
        elif user_input == "report":
            print_report()

        elif user_input in MENU:
            if check_resources(user_input):
                payment = process_coins()
                if handle_transaction(payment, user_input):
                    make_coffee(user_input)
        else:
            print("Invalid selection. Please choose espresso, latte, or cappuccino.")

coffee_machine()
