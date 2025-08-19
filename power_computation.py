def large_power():
    try:
        base = int(input('Enter The Base: '))
        exponent = int(input('Enter The Exponent: '))
        power_computation = base ** exponent
        if power_computation > 5000:
            return True
        else:
            return False
    except ValueError:
        print("Check Value Type")


print(large_power())
