import random

num = random.randint(1, 9)

# Game opening:
print("")
print("Hello, welcome to numguess where you guess nums.")
print("")
print("Please pick a number between 1 and 9.")
print("")

while True:
    # Game loop:
    try: 
        guessed_num = int(input("Enter your guess... "))
        print("")
    except ValueError: 
        print("")
        print("Please enter a valid integer.")
        print("")
        continue

    if guessed_num == num: 
        print("_ - _ - _ - _ - _ - _ - _ - _ - _ _ - _ - _ - _ - _ - _ - _ - _ - _")
        print("")
        print(f"* * * * You guessed {num}, which is the right num! * * * *")
        print("")
        print("* * * * How did you learn to read computer minds? * * * *")
        print("")
        print("_ - _ - _ - _ - _ - _ - _ - _ - _ _ - _ - _ - _ - _ - _ - _ - _ - _")
        print("")

        break
    elif guessed_num < num:
        print("Nope, think higher.")
        print("")
    elif guessed_num > num: 
        print("Go lower stupid.") 
        print("")
    
