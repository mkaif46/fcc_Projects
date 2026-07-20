def verify_card_number(arra):
    
    arra = arra.replace(" ", "")
    arra = arra.replace("-", "")

    
    digits = [int(arr) for arr in arra]
    digits.reverse()

    total_sum = 0

    
    unchanged_digits = digits[::2]
    digits_to_double = digits[1::2]

    
    for d in digits_to_double:
        doubled = d * 2
        if doubled > 9:
            total_sum += sum(map(int, str(doubled)))
        else:
            total_sum += doubled

    
    total_sum += sum(unchanged_digits)

    
    if total_sum % 10 == 0:
        return "VALID!"
    else:
        return "INVALID!"