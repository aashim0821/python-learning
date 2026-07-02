# --- File I/O Challenge ---

# 1. Use the 'with open(...)' method to open "target_ips.txt" in Read ("r") mode.
# 2. Inside the 'with' block, read the file and save the text to a variable.
# 3. Print that variable to the screen.
# Write your code below:
with open('target_ips.txt', 'r') as file:
    x=file.read()
    print(x)
