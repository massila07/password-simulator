import random
import string
import time

characters = string.ascii_lowercase

def generate_guess(length):
    guess = ""
    for _ in range(length):
        guess += random.choice(characters)
    return guess

password = input("Enter a password: ")

attempts = 0
start_time = time.time()

while True:
    guess = generate_guess(len(password))
    attempts += 1

    if guess == password:
        break

end_time = time.time()


print("Password found: ", guess)
print("Attempts: ", attempts)
print("Time taken: ", end_time - start_time, "seconds")