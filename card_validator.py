def luhn_check(card_number):
    digits = [int(d) for d in card_number]
    checksum = 0
    reverse = digits[::-1]

    for i, digit in enumerate(reverse):
        if i % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9
        checksum += digit

    return checksum % 10 == 0

card = input("Card Number: ")
print("Valid Card" if luhn_check(card) else "Invalid Card")
