# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    from collections import Counter
    count = Counter(numbers)
    return count.most_common(1)[0][0]

"""
Best-case: O(n) when all elements are unique.
Worst-case: O(n) for counting all elements.
Average-case: O(n) since we always count all elements.
Space complexity: O(k) where k is the number of unique elements.
Why this approach? Using Counter simplifies counting and finding the most common element.
Could it be optimized? No significant optimization as counting is necessary.
"""

# Test Cases for Problem 1
assert most_frequent([1, 3, 2, 3, 4, 1, 3]) == 3
assert most_frequent([1, 2, 2, 3, 3]) in [2, 3]
assert most_frequent([1]) == 1
assert most_frequent([1, 1, 2, 2, 3, 3, 4]) in [1, 2, 3]

# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

"""
Best-case: O(n) when there are no duplicates.
Worst-case: O(n) when all elements are duplicates.
Average-case: O(n) as we check each element once.
Space complexity: O(n) for the set and result list.
Why this approach? Using a set allows for O(1) average-time complexity for lookups.
Could it be optimized? Not significantly; this is efficient for the problem.
"""

# Test Cases for Problem 2
assert remove_duplicates([4, 5, 4, 6, 5, 7]) == [4, 5, 6, 7]
assert remove_duplicates([1, 2, 2, 3, 4]) == [1, 2, 3, 4]
assert remove_duplicates([]) == []
assert remove_duplicates([1, 1, 1]) == [1]

# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    seen = set()
    pairs = set()
    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.add((min(num, complement), max(num, complement)))
        seen.add(num)
    return list(pairs)

"""
Best-case: O(n) when no pairs exist.
Worst-case: O(n) when all elements form pairs.
Average-case: O(n) as we process each element once.
Space complexity: O(n) for the set of seen elements.
Why this approach? Using a set allows for quick lookups for complements.
Could it be optimized? No significant optimizations are needed.
"""

# Test Cases for Problem 3
assert find_pairs([1, 2, 3, 4], 5) == [(1, 4), (2, 3)]
assert find_pairs([1, 1, 1, 1], 2) == [(1, 1)]
assert find_pairs([1, 2, 3], 6) == []
assert find_pairs([], 5) == []

# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    capacity = 2
    lst = []
    for i in range(n):
        if len(lst) == capacity:
            print(f"Resizing from {capacity} to {capacity * 2}")
            capacity *= 2
        lst.append(i)
    return lst

"""
Resizes happen when the list reaches capacity.
Worst-case for a single append: O(n) when resizing occurs.
Amortized time per append overall: O(1) because resizing happens infrequently.
Space complexity: O(n) for storing n elements.
Why does doubling reduce the cost overall? It distributes the resizing cost over multiple operations.
"""

# Test Cases for Problem 4
add_n_items(6)  # Should print resizing messages

# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    totals = []
    current_sum = 0
    for num in nums:
        current_sum += num
        totals.append(current_sum)
    return totals

"""
Best-case: O(n) when input list is empty.
Worst-case: O(n) for processing all elements.
Average-case: O(n) as we iterate through the list.
Space complexity: O(n) for the output list.
Why this approach? Straightforward iteration allows for easy accumulation of totals.
Could it be optimized? No significant optimizations are necessary.
"""

# Test Cases for Problem 5
assert running_total([1, 2, 3, 4]) == [1, 3, 6, 10]
assert running_total([]) == []
assert running_total([5]) == [5]
assert running_total([1, -1, 1]) == [1, 0, 1]

