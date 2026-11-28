# TEST TABLE (Expectation)
# Item 1 total: 229.00
# Item 2 total: 229.00
# Item 3 total: 341.00


# SOFTWARE
def calculate_subtotal(price: float, quantity: int) -> float:

    """
    Calculates subtotal from price and quantity.
    
    Args:
        price (float): The base price before tax.
        quantity (int): The quantity of the product.
        
    returns:
        float: The calculated price, quantity, tax and shipping (subtotal).
    """

    subtotal = float(price * quantity)

    return subtotal


def calculate_tax(subtotal: float, rate: float) -> float:
    """
    Calculates tax from subtotal and tax rate (e.g., 0.07).

    Args:
        subtotal (float): Taking from calculate_subtotal()
        rate (float): Tax rate

    Returns:
        float: Returns the tax amount.
    """

    tax = float(subtotal * rate)

    return tax

def calculate_total(subtotal: float, tax: float, shipping: float) -> float:
    """
    Adds subtotal, tax, and shipping together.

    Args:
        subtotal (float): Taking for calculate_subtotal()
        tax (float): The tax
        shipping (float): The shipping fee

    Returns:
        float: Returns the final total.
    """
    
    total = subtotal + tax + shipping

    return total

def main():
    sub1 = calculate_subtotal(100.0, 2)
    tax1 = calculate_tax(sub1, 0.07)
    total1 = calculate_total(sub1, tax1, 15.00)
    print(f"Item 1 total: {total1:.2f}")

    sub2 = calculate_subtotal(50.0, 4)
    tax2 = calculate_tax(sub2, 0.07)
    total2 = calculate_total(sub2, tax2, 15.00)
    print(f"Item 2 total: {total2:.2f}")

    sub3 = calculate_subtotal(300.0, 1)
    tax3 = calculate_tax(sub3, 0.07)
    total3 = calculate_total(sub3, tax3, 20.00)
    print(f"Item 3 total: {total3:.2f}")

if __name__ == "__main__":
    main()