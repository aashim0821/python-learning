# --- CONCEPT: DATA STRUCTURES & ALGORITHMS (DSA) ---
# In software interviews, you will almost always be asked DSA questions.
# The most common data structure is the Array (which in Python is called a List).
# This is a classic interview question known as "Two Sum".

# THE PROBLEM:
# You are given a list of integers called `nums`, and an integer `target`.
# You must find the TWO numbers in the list that add up to the target, 
# and return their exact indices (their positions in the list).

# Example:
# nums = [2, 7, 11, 15]
# target = 9
# Output should be [0, 1] because nums[0] + nums[1] == 9

def two_sum(nums, target):
    # Loop i from index 0 to len(nums) - 1
    for i in range(len(nums)):
        # Loop j starting from the element right after i
        for j in range(i + 1, len(nums)):
            # Check if the sum of the two elements equals target
            if nums[i] + nums[j] == target:
                return [i, j]


# --- TEST CASES (Do not change) ---
if __name__ == "__main__":
    print("Running tests...")
    assert two_sum([2, 7, 11, 15], 9) == [0, 1], "Test 1 Failed"
    assert two_sum([3, 2, 4], 6) == [1, 2], "Test 2 Failed"
    assert two_sum([3, 3], 6) == [0, 1], "Test 3 Failed"
    print("All tests passed! You are ready for a coding interview!")