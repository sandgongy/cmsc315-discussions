"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    if start not in graph:
        return []

    # The FIFO queue processes all nodes at one distance before the next.
    # DFS uses a stack or recursion to follow one branch before backtracking.
    queue = deque([start])
    visited = {start}
    order = []

    while queue:
        title = queue.popleft()
        order.append(title)
        for neighbor in graph[title]:
            if neighbor not in visited:
                # Schedule each newly discovered title for exploration once.
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    # Nodes are soccer videos. Undirected edges link videos with a shared topic.
    graph = {
        "Derby Highlights": ["Goals of the Week", "Derby Analysis"],
        "Goals of the Week": ["Derby Highlights", "Free Kick Clinic"],
        "Derby Analysis": ["Derby Highlights", "Free Kick Clinic", "Pressing Breakdown"],
        "Free Kick Clinic": ["Goals of the Week", "Derby Analysis", "Set Piece Tactics"],
        "Pressing Breakdown": ["Derby Analysis"],
        "Set Piece Tactics": ["Free Kick Clinic"],
    }
    for title, neighbors in graph.items():
        print(f"{title}: {', '.join(neighbors)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    start = "Derby Highlights"
    # The queue visits direct matches before titles that take more hops to reach.
    print(f"From {start}: {' -> '.join(bfs(graph, start))}")

    new_title = "Derby Behind the Scenes"
    graph[start].append(new_title)
    graph[new_title] = [start]
    print(f"After linking {new_title}: {' -> '.join(bfs(graph, start))}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    isolated = "Youth Academy Tour"
    graph[isolated] = []
    print(f"Isolated start returns only itself: {bfs(graph, isolated)}")
    print(f"Isolated title reachable from {start}: {isolated in bfs(graph, start)}")
    print(f"Missing title returns an empty list: {bfs(graph, 'Missing Title')}")
    print(f"Empty catalog returns an empty list: {bfs({}, start)}")
    print(f"Starting from another title changes the order: {bfs(graph, 'Free Kick Clinic')}")



if __name__ == "__main__":
    main()
