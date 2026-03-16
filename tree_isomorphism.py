#!/usr/bin/env python3
"""Tree isomorphism — AHU canonical form comparison."""
from collections import deque

def tree_center(n, adj):
    if n == 1: return [0]
    deg = [len(adj[i]) for i in range(n)]; leaves = deque(i for i in range(n) if deg[i] <= 1)
    rem = n
    while rem > 2:
        new_leaves = []
        for u in leaves:
            for v in adj[u]:
                deg[v] -= 1
                if deg[v] == 1: new_leaves.append(v)
            rem -= 1
        leaves = deque(new_leaves)
    return list(leaves)

def canonical(adj, root):
    n = len(adj); parent = [-1]*n; order = []
    q = deque([root]); visited = [False]*n; visited[root] = True
    while q:
        u = q.popleft(); order.append(u)
        for v in adj[u]:
            if not visited[v]: visited[v]=True; parent[v]=u; q.append(v)
    labels = [""]*n
    for u in reversed(order):
        children_labels = sorted(labels[v] for v in adj[u] if v != parent[u])
        labels[u] = "(" + "".join(children_labels) + ")"
    return labels[root]

def are_isomorphic(n1, adj1, n2, adj2):
    if n1 != n2: return False
    c1 = tree_center(n1, adj1); c2 = tree_center(n2, adj2)
    forms1 = {canonical(adj1, c) for c in c1}
    forms2 = {canonical(adj2, c) for c in c2}
    return bool(forms1 & forms2)

def main():
    adj1 = [[1,2],[0,3],[0],[1]]
    adj2 = [[1],[0,2,3],[1],[1]]
    print(f"Isomorphic: {are_isomorphic(4, adj1, 4, adj2)}")

if __name__ == "__main__": main()
