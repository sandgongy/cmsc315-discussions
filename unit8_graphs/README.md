# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

## Implementation and results

I created an adjacency list with 6 soccer streaming titles. I used BFS to search through this graph. I created a queue, as is standard with BFS, to keep track of nodes. I also used a visited list to prevent nodes from being visited twice as would be possible with different paths to the same node in this graph.

My first search was Derby Highlights. The next nodes in the search order were Goals of the Week, Derby Analysis, Free Kick Clinic, and Pressing Breakdown. Last was Set Piece Tactics. I later connected Derby Behind the Scenes to the start node as well, placing it with other titles that are one step away from the start title. This title was placed before Free Kick Clinic. Since this graph was not connected, BFS runs in O(V+E) time to explore the visited nodes and uses O(V) space.

| Case | Observed result |
| --- | --- |
| Different starting title | Free Kick Clinic appeared first and its direct neighbors followed. |
| Disconnected title | The traversal from Derby Highlights skipped Youth Academy Tour. Starting at Youth Academy Tour returned only that title. |
| Missing starting title | The search returned an empty list. |
| Empty graph | The search returned an empty list. |

I modeled a "More Like This" recommendation based on traversal order. Videos with more links to the initial video were recommended first. For the discovery feature, I would use DFS to allow users to follow more specific, specialized videos about set pieces before having to return to a broader topic.