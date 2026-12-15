# classmate_smoothie.py

def has_enough(ingredients, supplies):
    """Return True if supplies cover every ingredient."""
    for item in ingredients:
        if ingredients[item] > supplies[item]:
            print(f"Sorry, there is not enough {item}.")
            return False
        else:
            return True


def payment_covers(paid, price):
    """Return True if paid covers price and give change. Otherwise refund."""
    if paid > price:
        change = round(price - paid, 2)
        print(f"Here is ${change:.2f} in change.")
        return True

    print(f"Sorry, that is not enough money. ${paid:.2f} refunded.")
    return False


# These two starter tests appear to work.
print(has_enough({"ice": 4, "juice": 6}, {"ice": 20, "juice": 24, "yogurt": 12}))
print(payment_covers(1.00, 2.50))

# Test the yogurt check.
print(has_enough(
    {"ice": 4, "juice": 4, "yogurt": 4},
    {"ice": 20, "juice": 24, "yogurt": 2},
))

# Test paying more than the price.
print(payment_covers(4.00, 3.75))

# Test paying the exact price.
print(payment_covers(3.25, 3.25))