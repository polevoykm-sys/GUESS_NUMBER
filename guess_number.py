from random import randint

number = randint(1, 100)
print('Guess a number from 1 to 100')

while True:
    x = int(input())

    if x < number:
        print("Lozer, number biger")
    elif x > number:
        print("Omg, number smaller") 
    else:
        break
print("Sigma, correct answer is", number)