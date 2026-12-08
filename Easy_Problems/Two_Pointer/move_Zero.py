# Logic — Two Pointers:
# We'll use two pointers:
# - i → Tracks the position where the next non-zero element should go.
# - j → Traverses the entire array and searches for non-zero elements.

# Approach:
# 1. Initialize i = 0 and j = 0.
# 2. Start traversing the array using j.
# 3. If arr[j] is non-zero, swap arr[i] and arr[j].
# 4. Increment i because we've placed one non-zero element in its correct position.
# 5. Continue until j reaches the end.


def moveZeroes(arr):
    i = 0

    for j in range(len(arr)):
        if arr[j] != 0:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    return arr

arr = [0, 1, 0, 3, 12]

print(moveZeroes(arr))




# Complexity Analysis
# - Time Complexity: O(n) — We traverse the array once.
# - Space Complexity: O(1) — No extra array is created.
                                                                                                                                                                                                                                                                                                                                                                                        