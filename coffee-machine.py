from decimal import Decimal

MENU = {
    "espresso": {
        "ingredients": {"water": 50, "milk": 0, "coffee": 18},
        "cost": Decimal("1.50"),
    },
    "latte": {
        "ingredients": {"water": 200, "milk": 150, "coffee": 24},
        "cost": Decimal("2.50"),
    },
    "cappuccino": {
        "ingredients": {"water": 250, "milk": 100, "coffee": 24},
        "cost": Decimal("3.00"),
    },
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
profit = Decimal("0.00")


def print_report(current_resources: dict[str, int], current_profit: Decimal) -> None:
    """Print current resource levels and collected revenue."""
    print(f"Water: {current_resources['water']}ml")
    print(f"Milk: {current_resources['milk']}ml")
    print(f"Coffee: {current_resources['coffee']}g")
    print(f"Money: ${current_profit:.2f}")


def is_resource_sufficient(order_ingredients: dict[str, int], current_resources: dict[str, int]) -> bool:
    """Return True if sufficient resources exist for the drink, else False."""
    for item, required_amount in order_ingredients.items():
        if current_resources.get(item, 0) < required_amount:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True


def process_coins() -> Decimal:
    """Prompt for coins and return total value in dollars as Decimal."""
    print("Please insert coins.")
    quarters = int(input("How many quarters?: ")) * Decimal("0.25")
    dimes = int(input("How many dimes?: ")) * Decimal("0.10")
    nickels = int(input("How many nickels?: ")) * Decimal("0.05")
    pennies = int(input("How many pennies?: ")) * Decimal("0.01")
    return quarters + dimes + nickels + pennies


def is_transaction_successful(money_received: Decimal, drink_cost: Decimal) -> bool:
    """Validate payment, dispense change if needed, and update profit."""
    global profit
    if money_received < drink_cost:
        print("Sorry, that's not enough money. Money refunded.")
        return False
    change = money_received - drink_cost
    if change > Decimal("0.00"):
        print(f"Here is ${change:.2f} in change.")
    else:
        print("Thank you for the exact amount.")
    profit += drink_cost
    return True


def make_coffee(drink_name: str, order_ingredients: dict[str, int], current_resources: dict[str, int]) -> None:
    """Deduct required ingredients and serve the drink."""
    for item, required_amount in order_ingredients.items():
        current_resources[item] -= required_amount
    print(f"Here is your {drink_name}. Enjoy!")


def main() -> None:
    """Main loop to run the coffee machine."""
    is_on = True
    while is_on:
        choice = input("What would you like? (espresso/latte/cappuccino): ").strip().lower()
        if choice == "off":
            is_on = False
        elif choice == "report":
            print_report(resources, profit)
        elif choice in MENU:
            drink = MENU[choice]
            if is_resource_sufficient(drink["ingredients"], resources):
                payment = process_coins()
                if is_transaction_successful(payment, drink["cost"]):
                    make_coffee(choice, drink["ingredients"], resources)
        else:
            print("Invalid selection. Please choose espresso, latte, cappuccino, report, or off.")


if __name__ == "__main__":
    main()
