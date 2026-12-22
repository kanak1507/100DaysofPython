from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
machine_on = True
while machine_on:
    options = menu.get_items()
    choice = input(f"What would you like to have?:{options}")
    if choice == "report":
        report = coffee_maker.report()
        print(money_machine.report())
        print(report)
    elif choice == "off":
        machine_on = False
        print("Thank you for your time!")
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
            coffee_maker.make_coffee(drink)
