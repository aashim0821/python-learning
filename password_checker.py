def check_password_strength(password):
    score = 0
    if len(password) >=8:
        score +=1
    # 1. Check if the password is at least 8 characters long
    # (Your code here: if it is, add 1 to score)
    for i in password:
        if i.isupper():
            score += 1
            break
    # 2. Check if the password contains at least one uppercase letter
    # (Your code here: if it is, add 1 to score)
    for j in password:
        if j.isdigit():
            score += 1
            break
    # 3. Check if the password contains at least one digit (number)
    # (Your code here: if it is, add 1 to score)
    for k in password:
        if k in "!@#$%^&*()-_=+[]{}|;:',.<>?/":
            score += 1
            break
    # 4. Check if the password contains at least one special character (e.g., @, #, $, !, etc.)
    # (Your code here: if it is, add 1 to score)
    
    return score

# --- Test Cases ---
# Don't change the code below. Run this file to test your function!
if __name__ == "__main__":
    print("Testing your function...")
    assert check_password_strength("hello") == 0, "Failed 'hello': Should be 0"
    assert check_password_strength("helloWORLD") == 2, "Failed 'helloWORLD': Should be 2 (length, uppercase)"
    assert check_password_strength("helloWORLD123") == 3, "Failed 'helloWORLD123': Should be 3 (length, upper, digit)"
    assert check_password_strength("hW1@short") == 4, "Failed 'hW1@short': Should be 4 (all conditions met)"
    
    print("🎉 All tests passed! Great job!")