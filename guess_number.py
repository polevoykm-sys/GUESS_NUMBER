from random import randint

number = randint(1, 100)
print('Угадай число от 1 до 100')

while True:
    x = int(input())

    if x < number:
        print("больше")
    elif x > number:
        print("Меньше") 
    else:
        break
print("Хорош, правильный ответ", number)