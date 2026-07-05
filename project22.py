import random
import string

password_length = int(input("Enter the desired password length: "))

character_pool = string.ascii_letters  

password = "".join(random.choice(character_pool) for _ in range(password_length))

print("Your random password is:", password)
