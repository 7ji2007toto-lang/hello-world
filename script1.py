# a Luhn credit card validator
while True:
    sum_odd = 0
    sum_dub = 0
    credit_card = input("Enter a credit card number: ")
    if len(credit_card) < 12:
        print("too short!")
        continue
    credit_card = credit_card.replace("-", "")
    credit_card = credit_card.replace(" ", "")
    credit_card = credit_card[::-1]
    try:
        for i in credit_card[::2]:
            i = int(i)
            sum_odd += i
        for j in credit_card[1::2]:
            j = int(j)
            j *= 2
            if j > 9:
                j -= 9
            sum_dub += j
        total = sum_dub + sum_odd
        if total % 10 == 0:
            print("Valid")
            break
        else:
            print("Invalid")
            continue
    except ValueError:
        print("Invalid input!")
        continue