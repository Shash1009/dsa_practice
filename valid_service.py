# You are given three lists of equal length:
# service_ids → list of service identifiers (strings)
# statuses → list of status values for each service at that timestamp
# timestamps → list of integer timestamps corresponding to each event

"""
A service is considered valid if ALL of the following conditions are met (after ordering its events by timestamp):

1️⃣ Its status sequence contains only “UP” or “DOWN”
2️⃣ Its first status is DOWN
3️⃣ Its final status is UP

Your task is to:

Return the number of services that are valid according to these rules.

📘 Sample Input

["A", "A", "B", "A", "B", "C"]
["DOWN", "UP", "DOWN", "DOWN", "UP", "UP"]
[5, 10, 1, 2, 8, 3]

"""

from collections import defaultdict

def count_valid_services(service_ids, statuses, timestamps):
    # Group events per service
    events = defaultdict(list)
    for sid, st, ts in zip(service_ids, statuses, timestamps):
        events[sid].append((ts, st.upper()))
    
    valid_count = 0
    
    for sid, ev_list in events.items():
        # Sort events for each service by timestamp
        ev_list.sort()
        
        # Extract status sequence in order
        seq = [st for _, st in ev_list]
        
        # Condition 1: only UP or DOWN allowed
        if any(st not in ("UP", "DOWN") for st in seq):
            continue
        
        # Condition 2: must start DOWN
        if seq[0] != "DOWN":
            continue
        
        # Condition 3: must end UP
        if seq[-1] != "UP":
            continue
        
        # If all conditions pass
        valid_count += 1
    
    return valid_count

if __name__ == "__main__":
    service_ids = ["s1","s1","s1","s2","s2"]
    statuses    = ["DOWN","UP","UP","DOWN","UP"]
    timestamps  = [1, 5, 10, 2, 7]
    print(count_valid_services(service_ids, statuses, timestamps))