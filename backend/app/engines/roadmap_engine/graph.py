from typing import List, Dict, Set
from collections import deque, defaultdict

class SkillGraph:
    """
    Directed Acyclic Graph (DAG) representation of learning dependencies.
    """
    def __init__(self):
        self.adj_list = defaultdict(list)
        self.in_degree = defaultdict(int)
        self.nodes = set()

    def add_node(self, skill: str):
        if skill not in self.nodes:
            self.nodes.add(skill)
            if skill not in self.in_degree:
                self.in_degree[skill] = 0

    def add_edge(self, prereq: str, skill: str):
        self.add_node(prereq)
        self.add_node(skill)
        self.adj_list[prereq].append(skill)
        self.in_degree[skill] += 1

    def topological_sort(self) -> List[str]:
        """Returns nodes in a valid topological order."""
        queue = deque([node for node in self.nodes if self.in_degree[node] == 0])
        order = []
        
        # We need a copy of in-degree since we modify it
        in_degree_copy = self.in_degree.copy()

        while queue:
            current = queue.popleft()
            order.append(current)

            for neighbor in self.adj_list[current]:
                in_degree_copy[neighbor] -= 1
                if in_degree_copy[neighbor] == 0:
                    queue.append(neighbor)

        # If order doesn't contain all nodes, there's a cycle (handle gracefully)
        if len(order) != len(self.nodes):
            missing = self.nodes - set(order)
            order.extend(list(missing))
            
        return order
