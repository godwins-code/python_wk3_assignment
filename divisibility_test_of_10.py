def divisible_by_ten():
    try:
        num = float(input('Enter Any Number: '))
        if num % 10 == 0:
            return True
        else:
            return False

    except ValueError:
        print("Check Value Type of your number")


print(divisible_by_ten())
