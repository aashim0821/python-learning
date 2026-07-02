# --- CONCEPT: TIME COMPLEXITY & OPTIMIZATION ---
# Your previous solution used nested loops:
# for i in range(len(nums)):
#     for j in range(i + 1, len(nums)):
#
# In Computer Science, we measure efficiency using Big O notation.
# Because you check almost every pair, the execution time grows quadratically.
# Time Complexity: O(N^2)
# Space Complexity: O(1) (You didn't use any extra memory).

# Can we do better? Yes! We can solve it in O(N) time (linear time) using a Hash Map.
# In Python, a Hash Map is implemented as a Dictionary `{}`.
# Reading and writing to a dictionary takes O(1) time (constant time) on average.

# THE ALGORITHM:
# As we iterate through the list of numbers, we can calculate the "complement" (what number we need to reach the target).
# complement = target - num
# If the complement is already in our dictionary, we found the pair!
# Otherwise, we add the current number and its index to our dictionary: `seen[num] = index`

def two_sum_optimized(nums, target):
    seen = {} # Dictionary to store: { number: index }
    
    # --- YOUR CHALLENGE ---
    # 1. Loop through the list using `enumerate(nums)` to get both index and value.
    #    For example: `for i, num in enumerate(nums):`
    # 2. Calculate the complement: `target - num`
    # 3. Check if the complement is in the `seen` dictionary.
    # 4. If it is, return the list containing `[seen[complement], i]`.
    # 5. If it is not, store the current number in the dictionary: `seen[num] = i`
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

# --- TEST CASES (Do not change) ---
if __name__ == "__main__":
    print("Running optimized tests...")
    assert two_sum_optimized([2, 7, 11, 15], 9) == [0, 1], "Test 1 Failed"
    assert two_sum_optimized([3, 2, 4], 6) == [1, 2], "Test 2 Failed"
    assert two_sum_optimized([3, 3], 6) == [0, 1], "Test 3 Failed"
    print("All tests passed! You successfully optimized Two Sum to O(N)!")
