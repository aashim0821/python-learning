# --- INTEGRATION CHALLENGE: SERVER LOG ANALYZER ---
# This challenge combines EVERYTHING you've learned so far:
# 1. File I/O (reading logs)
# 2. OOP (creating LogEntry objects)
# 3. Error Handling (ignoring corrupt lines)
# 4. Hash Maps / Dictionaries (counting event frequencies in O(N) time)

# ----------------- PART 1: OOP -----------------
class LogEntry:
    # 1. Write the constructor (__init__) to initialize:
    #    self.timestamp, self.level, self.ip, and self.message
    def __init__(self, timestamp, level, ip, message):
        self.timestamp = timestamp
        self.level = level
        self.ip = ip
        self.message = message


# ----------------- PART 2: FILE I/O & ERROR HANDLING -----------------
def parse_log_file(filepath):
    entries = []
    with open("server.log", "r") as file:
        for line in file:
            try:
                parts = line.split(" ", 4)
                timestamp = parts[0] + " " + parts[1]
                level = parts[2]
                ip = parts[3]
                message = parts[4].strip()
                entry = LogEntry(timestamp, level, ip, message)
                entries.append(entry)
            except IndexError:
                print(f"Skipping corrupt line: {line.strip()}")
    return entries



    # 2. Use a 'with open()' block to read the file line-by-line.
    # 3. Use a 'try/except' block to handle malformed lines.
    #    Hint: Splitting a normal line by spaces should yield at least 5 elements:
    #    parts = line.split(" ", 4)  # splits into maximum 5 segments
    #    If the line doesn't have enough spaces, parts[4] will throw an IndexError.
    # 4. If the line is valid, instantiate a LogEntry object and append it to `entries`.
    # 5. If it throws an IndexError, print "Skipping corrupt line: <line>" and continue.
    


# ----------------- PART 3: HASH MAPS (DICTS) -----------------
def analyze_log_levels(entries):
    # 6. Create an empty dictionary called `counts = {}`
    # 7. Loop through the list of LogEntry objects.
    # 8. Use the dictionary to count how many times each level (INFO, ERROR, WARNING) appears.
    #    Hint: If level is not in counts, set counts[level] = 1. Else, add 1.
    counts = {}
    for entry in entries:
        level = entry.level
        if level not in counts:
            counts[level] = 1
        else:
            counts[level] += 1
    return counts


# --- TEST SUITE (Do not modify) ---
if __name__ == "__main__":
    print("Parsing logs...")
    parsed_entries = parse_log_file("server.log")
    
    # Verify parsing and error handling
    assert len(parsed_entries) == 7, f"Expected 7 valid entries, got {len(parsed_entries)}"
    print("Parsing and Error Handling test passed!")
    
    # Verify analysis
    analysis = analyze_log_levels(parsed_entries)
    expected_analysis = {"INFO": 2, "ERROR": 4, "WARNING": 1}
    assert analysis == expected_analysis, f"Expected {expected_analysis}, got {analysis}"
    
    print("Hash Map counting test passed!")
    print("Outstanding job! You have mastered Phase 1!")
