# Question 1: Create a function to calculate the final price after a discount.
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        # Calculate the discounted price
        final_price = price - (price * (discount_percent / 100))
        return final_price
    else:
        # Return the original price if the discount is less than 20%
        return price

# Question 2: Prompt the user for input and use the function.
try:
    # Get user input for price and discount
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))

    # Call the function with the user's input
    final_price = calculate_discount(original_price, discount_percentage)

    # Print the final result
    if final_price != original_price:
        print(f"The final price after the discount is: ${final_price:.2f}")
    else:
        print(f"No discount was applied. The original price is: ${original_price:.2f}")

except ValueError:
    print("Invalid input. Please enter valid numbers.")