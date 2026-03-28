import random
number = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Угадай число: "))
    attempts += 1

    if guess < number:
        print("Больше")

    elif guess > number:
        print("Меньше")

    else:
        print(f"Ты угадал! Попыток: {attempts}")
        break