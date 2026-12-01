# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

## Implementation and results

This implementation of bubble sort uses the adjacent swap method. In addition, it exits early after a single pass where no swaps are made.

The merge sort implementation recursively splits the input into two lists until they have been reduced to size 1 or 2. It then merges those sublists using two index variables.

Both implementations return a new list and accept an optional key parameter.

The bubble sort implementation only swaps elements when the element being compared is greater than the element immediately preceding it (strictly out of order).

The merge sort implementation takes elements from the left side first when there is a tie.

All six data sets (two numeric data sets, empty list, singleton, sorted list, reversed-sorted list) plus the streaming record examples (Final Replay, Opening Match) all produce identical results to Python's built-in `sorted()` function.

| Algorithm | Best time | Average/worst time | Extra space in this implementation |
|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n) for the required copy |
| Merge Sort | O(n log n) | O(n log n) | O(n) peak, including temporary lists |

I sorted the streaming titles by descending rating. To handle a large trending feed, I would sort contiguous chunks of the feed across multiple workers and then merge the results in the order of the chunks, taking the earlier chunk first in case of a tie. This would maintain a stable ordering in the local example and would need to take into account the network transfer and the cost of merging in a distributed deployment.