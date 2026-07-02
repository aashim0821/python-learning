# --- CONCEPT: ERROR HANDLING ---
# When a Python script encounters a fatal error, it crashes immediately.
# In cybersecurity or web development, we never want the server to crash just because a user did something wrong.
# We use a "try / except" block to catch errors gracefully.

# Syntax:
# try:
#     <dangerous code that might crash>
# except ExceptionName:
#     <what to do if it crashes>

# --- YOUR CHALLENGE ---
# The code below crashes if the user types "0" (because you can't divide by zero).
# It throws a "ZeroDivisionError".
# 1. Wrap the dangerous code in a `try` block.
# 2. Add an `except ZeroDivisionError:` block that prints "You cannot divide by zero!" instead of crashing.

print("Welcome to the Divider Tool!")
user_input = int(input("Enter a number to divide 100 by: "))

# --- DANGEROUS CODE BELOW ---
# Put this inside a try block!
try:
    result = 100 / user_input
    print(f"The result is: {result}")
except ZeroDivisionError:
    print("You cannot dicide by zero")
# --- DANGEROUS CODE ABOVE ---

print("Program finished successfully.")
