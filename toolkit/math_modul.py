import math

# 1. .Calculate Factorial
def factorial(num):
    if num < 0:
        return None
    return math.factorial(int(num))


# 2. Solve Compound Interest

def compound_interest(principal, rate, years):
    amount = principal * (1 + rate/100) ** years
    interest = amount - principal
    return interest

# 3. Trigonometric Calculation

def trigno(angle_degrees):
    rad = math.radians(angle_degrees)
    return math.sin(rad), math.cos(rad), math.tan(rad)

# 4. Area of Geometric shapes

def area_circle(radius):
    return math.pi * radius ** 2

def area_rectangle(length,width):
    return length * width

def area_triangle(base,height):
    return 0.5 * base * height


# 5. Logarithm
def logarithm(number):
    if number <= 0:
        return None
    return math.log10(number)