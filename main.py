import time
import sys
import random

chars = [
    "%", "$", "#", "@", "!", "*", "&",
    "0","1","2","3","4","5","6","7","8","9",
    "a","b","c","d","e","f","g","h","i","j",
    "k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z",
    "A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q",
    "R","S","T","U","V","W","X","Y","Z"
]

print("Welcome to Password Generator!")
time.sleep(2)

while True:
    try:
        length_input = int(input("Enter the length of the password (5–13): "))
        if 5 <= length_input <= 13:
            print("Length valid!")
            time.sleep(1)
            break
        else:
            print("Input must be between 5 and 13 characters.")
            time.sleep(1)
    except ValueError:
        print("Invalid input. Please enter a number.")
        time.sleep(1)

dots = [".", "..", "..."]
start_time = time.time()
while time.time() - start_time < 6:
    for d in dots:
        if time.time() - start_time >= 6:
            break
        sys.stdout.write(f"\rGenerating{d}   ")
        sys.stdout.flush()
        time.sleep(0.5)

password = "".join(random.sample(chars, length_input))
print(f"\nYour password is: {password}")
