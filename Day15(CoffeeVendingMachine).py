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
}
profit = 0
def sufficient_ingredients(ordered_ingredients):
    for item in ordered_ingredients:
        if ordered_ingredients[item] > resources[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True
def coin_payment():
    print("Insert the coins")
    total = float(input("how many quarters?: ")) * 0.25
    total += float(input("how many dimes?: ")) * 0.1
    total += float(input("how many nickles?: ")) * 0.05
    total += float(input("how many pennies?: ")) * 0.01
    return total
def transaction(money_received, drink_cost):
    if money_received >= drink_cost:
        change = money_received - drink_cost
        print(f"Your change is ${change}")
        global profit
        profit+=change
        return True
    else:
        print("It is not sufficient. We have refunded your money.")
        return False
def ordered_drink(drinks,ordered_ingredients):
    for item in ordered_ingredients:
        resources[item] -= ordered_ingredients[item]
        print(f"Here is your {drinks} ☕️. Enjoy!")
switch = True
while switch:
    preference =  input("What would you like?(espresso/latte/cappuccino): ").lower()
    if preference == "off":
        switch = False
    elif preference == "report":
        print("Here is your report.")
        print(f"Water: {resources['water']}")
        print(f"Milk: {resources['milk']}")
        print(f"Coffee: {resources['coffee']}")
    else:
        drink = MENU[preference]
        if sufficient_ingredients(drink["ingredients"]):
            payment = coin_payment()
        if transaction(payment, drink["ingredients"]):
            ordered_drink(drink["ingredients"], drink["cost"])
