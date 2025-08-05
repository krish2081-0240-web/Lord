total = 0
i = 0



while True:
    user= int(input("enter the number"))
    if user==0:
        break
    elif user ==10:
        continue
    total += user
     



print(total)