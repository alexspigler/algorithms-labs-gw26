"""Complete the Lab 11 max-flow TODO. Keep inputs unchanged."""
from collections import deque


def bfs_path(residual, source, sink):
    """Provided: return parents along a fewest-edge path, or None."""
    parent = [None] * len(residual)
    parent[source] = source
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in range(len(residual)):
            if parent[v] is None and residual[u][v] > 0:
                parent[v] = u
                if v == sink:
                    return parent
                queue.append(v)
    return None


def edmonds_karp(capacity, source, sink):
    """Return the maximum flow value and a matching flow matrix."""
    # TODO 3.2: implement the corresponding README pseudocode
    residual = [list(row) for row in capacity]
    total = 0
    parent = bfs_path(residual, source, sink)
    while parent is not None:
        path = []
        v = sink
        while v != source:
            u = parent[v]
            path.append((u, v))
            v = u
        b = min(residual[u][v] for u, v in path)
        for u, v in path:
            residual[u][v] -= b
            residual[v][u] += b
        total += b
        parent = bfs_path(residual, source, sink)
    size = len(capacity)
    flow = [
        [max(0, capacity[u][v] - residual[u][v]) for v in range(size)]
        for u in range(size)
    ]
    return total, flow


if __name__ == "__main__":
    from lab_checks import check_flow

    raise SystemExit(check_flow(edmonds_karp))
