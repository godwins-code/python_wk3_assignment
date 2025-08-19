def calculate_discount():
    try:

        price = float(input('Enter Price: '))
        discount_percent = float(input('Enter Discount Percent: '))
        if discount_percent >= 20:
            new_price = price - (price * discount_percent/100)
            return new_price
        else:
            return price

    except ValueError:
        print("Check Value Type!")


print(calculate_discount())
