from datetime import datetime

# Date format used across the project
DATE_FORMAT = "%d-%m-%Y"

# Personalized categories for FinanceFlow-Python
CATEGORIES = ["Food", "Learning", "Subscriptions", "Travel", "Personal", "Savings"]


def get_date(prompt, allow_default=False):
    """
    Gets a valid date from the user.
    Allows default (today's date) if enabled.
    """
    date_str = input(prompt)

    if allow_default and not date_str:
        return datetime.today().strftime(DATE_FORMAT)

    try:
        valid_date = datetime.strptime(date_str, DATE_FORMAT)
        return valid_date.strftime(DATE_FORMAT)
    except ValueError:
        print("❌ Invalid date format. Please use dd-mm-yyyy.")
        return get_date(prompt, allow_default)


def get_amount():
    """
    Gets a valid transaction amount from the user.
    """
    try:
        amount = float(input("Enter the amount: "))
        if amount <= 0:
            raise ValueError
        return amount
    except ValueError:
        print("❌ Amount must be a positive number.")
        return get_amount()


def get_category():
    """
    Displays category options and returns selected category.
    """
    print("\nSelect a category:")
    for index, category in enumerate(CATEGORIES, start=1):
        print(f"{index}. {category}")

    try:
        choice = int(input("Enter category number: "))
        if 1 <= choice <= len(CATEGORIES):
            return CATEGORIES[choice - 1]
        else:
            raise ValueError
    except ValueError:
        print("❌ Invalid choice. Please select a valid category number.")
        return get_category()


def get_description():
    """
    Gets an optional description for the transaction.
    """
    return input("Enter a description (optional): ")
