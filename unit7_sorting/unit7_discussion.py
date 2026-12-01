"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst, key=lambda value: value):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    result = lst.copy()
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            # Equal keys stay in their original order.
            if key(result[index + 1]) < key(result[index]):
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result


def merge_sort(lst, key=lambda value: value):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Empty lists and singletons are already sorted.
    if len(lst) < 2:
        return lst.copy()
    midpoint = len(lst) // 2
    return merge(merge_sort(lst[:midpoint], key), merge_sort(lst[midpoint:], key), key)


def merge(left, right, key=lambda value: value):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # Take from the left half on ties to preserve input order.
        if key(right[j]) < key(left[i]):
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def compare(values, key=lambda value: value):
    bubble = bubble_sort(values, key)
    merged = merge_sort(values, key)
    expected = sorted(values, key=key)
    assert bubble == merged == expected
    print(f"Original:    {values}")
    print(f"Bubble Sort: {bubble}")
    print(f"Merge Sort:  {merged}")
    print("Both results match Python's stable sorted().")


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    compare([64, 12, 87, 31, 45, 19, 72, 28])

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    compare([3, -8, 14, 14, 0, -3, 6])

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    for explanation, values in [
        ("Empty input needs no comparisons.", []),
        ("A singleton is already sorted.", [42]),
        ("Sorted input lets Bubble Sort exit after one pass.", [2, 4, 6, 8]),
        ("Reversed input forces Bubble Sort to swap on every comparison.", [8, 6, 4, 2]),
    ]:
        print(explanation)
        compare(values)

    print("\n=== TRENDING STREAMS BY RATING ===")
    streams = [("Final Replay", 9), ("Season Recap", 7),
               ("Opening Match", 9), ("Studio Preview", 8)]
    # Negative scores rank highest first without changing the order of ties.
    compare(streams, key=lambda stream: -stream[1])




if __name__ == "__main__":
    main()
