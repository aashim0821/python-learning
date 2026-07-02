# --- EXTRA PRACTICE: SOLIDIFYING THE BASICS ---
# True mastery only comes with repetition. Do not rush.
# This file contains 3 separate, highly focused exercises targeting:
# 1. OOP State Management
# 2. Dictionary / Hash Map frequency counting
# 3. String manipulation and List Comprehensions

# =====================================================================
# EXERCISE 1: OOP State Management
# =====================================================================
# Goal: Build a class that manages internal state and enforces rules.
#
# Create a class named `SmartBulb`:
# - The constructor `__init__(self)` should set:
#   * `self.is_on` to False (Boolean)
#   * `self.brightness` to 0 (Integer, scale of 0-100)
# Methods to write:
# 1. `turn_on(self)`: Sets `self.is_on` to True and `self.brightness` to 100.
# 2. `turn_off(self)`: Sets `self.is_on` to False and `self.brightness` to 0.
# 3. `set_brightness(self, level)`: 
#    - If `level` is less than 0 or greater than 100, do not change anything.
#    - Otherwise, set `self.brightness` to `level`.
#    - If `self.brightness` becomes greater than 0, set `self.is_on` to True.
#    - If `self.brightness` becomes 0, set `self.is_on` to False.


class SmartBulb:
    def __init__(self):
        self.is_on = False
        self.brightness = 0

    def turn_on(self):
        self.is_on = True
        self.brightness = 100
        pass

    def turn_off(self):
        self.is_on = False
        self.brightness = 0
        pass

    def set_brightness(self, level):
        if level < 0 or level > 100:
            return
        self.brightness = level
        if self.brightness > 0:
            self.is_on = True
        else:
            self.is_on = False
        pass


# =====================================================================
# EXERCISE 2: Dictionary / Hash Map Frequency Counting
# =====================================================================
# Goal: Count occurrences of elements using a dictionary.
#
# Write a function `most_frequent_word(words)`:
# - It takes a list of strings (`words`).
# - It should count the frequency of each word using a dictionary.
# - It should return the word that appears the most times.
# - If the list is empty, return None.
#
# Example: most_frequent_word(["apple", "banana", "apple", "cherry"]) -> "apple"

def most_frequent_word(words):
    if words == []:
        return None
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return max(counts, key = counts.get)


# =====================================================================
# EXERCISE 3: List Comprehensions & String Parsing
# =====================================================================
# Goal: Parse data and filter collections in a single line.
#
# Write a function `extract_domains(emails)`:
# - It takes a list of email strings (e.g. ["aashim@google.com", "hacker@mit.edu"])
# - Using a SINGLE LINE list comprehension, return a new list containing:
#   * Only the domain names (the part after the "@" symbol).
#   * But ONLY for emails that end with ".edu" (educational domains).
#
# Example: extract_domains(["aashim@google.com", "hacker@mit.edu", "student@stanford.edu"]) 
#          should return: ["mit.edu", "stanford.edu"]

def extract_domains(emails):
    Domains = [email.split("@")[1] for email in emails if email.endswith(".edu")]
    return Domains


# =====================================================================
# TEST CASES (Do not modify)
# =====================================================================
if __name__ == "__main__":
    print("Testing Exercise 1 (SmartBulb)...")
    bulb = SmartBulb()
    assert bulb.is_on == False and bulb.brightness == 0, "Bulb should start off"
    bulb.turn_on()
    assert bulb.is_on == True and bulb.brightness == 100, "Bulb failed to turn on"
    bulb.set_brightness(50)
    assert bulb.is_on == True and bulb.brightness == 50, "Brightness set failed"
    bulb.set_brightness(150) # Invalid value, should ignore
    assert bulb.brightness == 50, "Brightness bounds check failed"
    bulb.set_brightness(0)
    assert bulb.is_on == False and bulb.brightness == 0, "Setting brightness to 0 should turn off bulb"
    print("Exercise 1 passed!")

    print("\nTesting Exercise 2 (Most Frequent Word)...")
    assert most_frequent_word([]) == None, "Empty list should return None"
    assert most_frequent_word(["a", "b", "a", "c", "a", "b"]) == "a", "Failed to find most frequent word"
    print("Exercise 2 passed!")

    print("\nTesting Exercise 3 (Extract Domains)...")
    emails = ["user1@gmail.com", "prof@harvard.edu", "user2@yahoo.com", "dean@yale.edu"]
    assert extract_domains(emails) == ["harvard.edu", "yale.edu"], "Domain extraction failed"
    print("Exercise 3 passed!")

    print("\nAll extra practice tests passed successfully!")
