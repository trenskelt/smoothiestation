# smoothie_machine.py
# Runs the student cafe's smoothie station: takes orders, checks supplies, takes payment.

# MENU["mango"]["price"] gives the mango price: 3.25.
# MENU["mango"]["ingredients"]["yogurt"] gives the yogurt amount: 4 oz.

MENU = {
    "berry": {
        "ingredients": {"ice": 4, "juice": 6},
        "price": 2.50,
    },
    "mango": {
        "ingredients": {"ice": 4, "juice": 4, "yogurt": 4},
        "price": 3.25,
    },
    "tropical": {
        "ingredients": {"ice": 3, "juice": 5, "yogurt": 6},
        "price": 3.75,
    },
}

STARTING_SUPPLIES = {
    "ice": 20,
    "juice": 24,
    "yogurt": 12,
}

MONEY_VALUES = {
    "dollar bills": 1.00,
    "quarters": 0.25,
    "dimes": 0.10,
    "nickels": 0.05,
}


def print_report(supplies, money):
    for item, amount in supplies.items():
        print(f"{item.capitalize()}: {amount} oz")
    print(f"Money: ${money:.2f}")


def has_enough(ingredients, supplies):
    for item in ingredients:
        if ingredients[item] > supplies[item]:
            print(f"Sorry, there is not enough {item}.")
            return False

    return True


def ask_count(money_name):
    """Ask until the answer is a whole number 0 or more."""
    while True:
        answer = input(f"How many {money_name}? ")

        try:
            count = int(answer)
            if count >= 0:
                return count
            print("The count cannot be negative.")
        except ValueError:
            print("Type a whole number, like 2.")


def take_payment():
    print("Please insert money.")
    total = 0.0

    for money_name, value in MONEY_VALUES.items():
        count = ask_count(money_name)
        total += count * value

    return round(total, 2)


def payment_covers(paid, price):
    if paid >= price:
        change = round(paid - price, 2)
        print(f"Here is ${change:.2f} in change.")
        return True

    print(f"Sorry, that is not enough money. ${paid:.2f} refunded.")
    return False


def make_smoothie(drink_name, ingredients, supplies):
    for item in ingredients:
        supplies[item] -= ingredients[item]

    print(f"Here is your {drink_name} smoothie.")


def main():
    supplies = dict(STARTING_SUPPLIES)
    money = 0.0
    is_open = True

    print("Smoothie station is open.")

    while is_open:
        choice = input(
            "What would you like? (berry/mango/tropical): "
        ).strip().lower()

        if choice == "close":
            is_open = False
        elif choice == "report":
            print_report(supplies, money)
        elif choice in MENU:
            drink = MENU[choice]

            if has_enough(drink["ingredients"], supplies):
                paid = take_payment()

                if payment_covers(paid, drink["price"]):
                    money += drink["price"]
                    make_smoothie(
                        choice,
                        drink["ingredients"],
                        supplies,
                    )
        else:
            print("That is not on the menu.")

    print("Smoothie station closed.")


main()