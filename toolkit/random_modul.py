import random
import string


# 1. Generate Random Number
def random_number(low,high):
    return random.randint(low,high)

# 2. Generate Random List

def random_list(size,low,high):
    numbers = []

    for i in range(size):
        num = random.randint(low,high)
        numbers.append(num)

    return numbers

# 3. Create Random Password

def random_password(length):
    char = string.ascii_letters + string.digits + "!@#$%&*"
    password = ""

    for i in range(length):
        password += random.choice(char)
    return password

# 4. Generate Random OTP

def random_otp():
    otp = ""

    for i in range(6):
        otp += str(random.randint(0,9))

    return otp

# 5. Random Sampling
def random_sample(data, count):
    return random.sample(data, count)


# 6. Dice Game
def dice_game():
    you = random.randint(1, 6)
    computer = random.randint(1, 6)

    if you > computer:
        result = "You win!"
    elif you < computer:
        result = "Computer wins!"
    else:
        result = "It's a tie!"

    return you, computer, result