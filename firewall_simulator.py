# --- FINAL PHASE 1 INTEGRATION: FIREWALL SIMULATOR ---
# This is your final challenge before moving to Phase 2.
# It acts as a bridge between Python programming and Network Security.

# ----------------- PART 1: OOP -----------------
# 1. Create a class named `Firewall`.
# 2. In the constructor `__init__(self, blocked_ips)`:
#    - Save the passed list of `blocked_ips` to `self.blocked_ips`.
# 3. Create a method `is_blocked(self, ip_address)`:
#    - Returns True if `ip_address` is in `self.blocked_ips`, otherwise returns False.

class Firewall:
    def __init__(self, blocked_ips):
        self.blocked_ips = blocked_ips

    def is_blocked(self, ip_address):
        if ip_address in self.blocked_ips:
            return True
        else:
            return False


# ----------------- PART 2: FILE I/O & ERROR HANDLING -----------------
def parse_traffic_log(filepath):
    # This list will hold tuples: (timestamp, source_ip, port, action)
    packets = []
    
    # 4. Open "traffic.log" in read mode using a context manager.
    # 5. Loop through each line and parse it using `try/except IndexError`.
    #    - Split each line by space. A valid line has 5 fields:
    #      parts = line.split()
    #      timestamp = parts[0]
    #      source_ip = parts[1]
    #      port = int(parts[2])  # Convert port to integer!
    #      protocol = parts[3]
    #      action = parts[4]
    #    - If it's valid, append a tuple to the list: `(source_ip, port, action)`
    #    - If it throws an IndexError (corrupt line), print "Corrupt line skipped" and continue.
    with open(filepath, "r") as file:
        for line in file:
            try:
                parts = line.split()
                timestamp = parts[0]
                source_ip = parts[1]
                port = int(parts[2])
                protocol = parts[3]
                action = parts[4]
                packets.append((source_ip, port, action))
            except IndexError:
                print("corrupt line skipped")
    return packets


# ----------------- PART 3: DICTIONARIES & COMPREHENSIONS -----------------
def analyze_blocked_traffic(packets, firewall):
    # 6. We want to find out how many times traffic was blocked on each port.
    #    Create an empty dictionary: `blocked_port_counts = {}`
    # 7. Loop through the `packets` list of tuples.
    #    For each packet:
    #    - Get the `source_ip`, `port`, and `action`.
    #    - Use the `firewall` object to check if the `source_ip` is blocked, OR check if `action == "BLOCK"`.
    #    - If it is blocked, use the `blocked_port_counts` dictionary to count the events per port.
    #      (e.g., if port 22 is blocked, increment its count in the dictionary).
    
    blocked_port_counts = {}
    for source_ip, port, action in packets:
        if firewall.is_blocked(source_ip) or action == "BLOCK":
            if port in blocked_port_counts:
                blocked_port_counts[port] += 1
            else:
                blocked_port_counts[port] = 1
    
    return blocked_port_counts


# --- TEST SUITE (Do not modify) ---
if __name__ == "__main__":
    print("Initializing Firewall...")
    # Block malicious IPs
    my_firewall = Firewall(["10.0.0.5", "172.16.0.4"])
    
    print("Parsing network traffic logs...")
    all_packets = parse_traffic_log("traffic.log")
    
    # Check parsing & error handling
    assert len(all_packets) == 8, f"Expected 8 valid packets, got {len(all_packets)}"
    print("Parsing and error handling tests passed!")
    
    # Check analysis & lookup logic
    report = analyze_blocked_traffic(all_packets, my_firewall)
    expected_report = {22: 2, 80: 2, 443: 1} # Ports where traffic was blocked
    
    assert report == expected_report, f"Expected {expected_report}, got {report}"
    print("Firewall dictionary counting tests passed!")
    print("Congratulations! You have officially conquered Phase 1!")
