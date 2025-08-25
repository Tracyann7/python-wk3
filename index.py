def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    
    Args:
        price: The original price of the item.
        discount_percent: The discount percentage.
        
    Returns:
        The final price after the discount is applied, or the original price if no discount
        is applied.
    """
    if discount_percent >= 20:
        final_price = price - (price * (discount_percent / 100))
        return final_price
    else:
        return price

# Prompt the user for input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))
    
    # Calculate the final price using the function
    final_price = calculate_discount(original_price, discount_percentage)
    
    # Print the result
    if final_price != original_price:
        print(f"The final price after the discount is: ${final_price:.2f}")
    else:
        print(f"No discount was applied. The original price is: ${original_price:.2f}")

except ValueError:
    print("Invalid input. Please enter valid numbers for the price and discount percentage.")