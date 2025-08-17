def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price  # No discount applied if less than 20%
def calculate_discount(original_price, discount_percent):
    if discount_percent > 0:
        discount_amount = original_price * (discount_percent / 100)
        final_price = original_price - discount_amount
        return final_price
    else:
        return original_price

# Prompt user for input
try:
    original_price = float(input("Enter the original price of the item: R"))
    discount_percent = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(original_price, discount_percent)

    if discount_percent > 0:
        print(f"The final price after a {discount_percent}% discount is: R{final_price:.2f}")
    else:
        print(f"No discount applied. The price remains: R{original_price:.2f}")
except ValueError:
    print("Please enter valid numeric values for price and discount.")

    # ...existing code...
except ValueError:
    print("Please enter valid numeric values for price and discount.")

input("Press Enter to exit...")
# ...existing code...
