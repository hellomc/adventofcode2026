from collections import defaultdict

class D6:
    def parse_input(self, fname):
        try:
            light_net = defaultdict(set)
            with open(fname, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    light_id, lights = line.strip().split('-')
                    connections = lights.split(',')
                    for cx in connections:
                        if cx:
                            light_net[int(light_id)].add(int(cx))
                            light_net[int(cx)].add(int(light_id))

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing the file {fname}.")
            raise

        return light_net

    def find_center(self, network) -> int:
        ecc = {}
        for start in list(network):
            seen, frontier, steps = {start}, {start}, 0
            while frontier:
                frontier = {n for u in frontier for n in network.get(u, ()) if n not in seen}
                if frontier:
                    seen |= frontier
                    steps += 1
            ecc[start] = steps if len(seen) == len(network) else float("inf")
        radius = min(ecc.values())
        return [] if radius == float("inf") else [u for u, d in ecc.items() if d == radius]

    def locate(self, network, anchors, target):
        # Lay the grid out from a corner (BFS distance from two adjacent corners), then
        # fit x = row + a, y = b +/- col to the anchors. shortcut: assumes a full rectangular grid.
        def bfs(s):
            dist, q = {s: 0}, [s]
            for u in q:
                for v in network[u]:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        q.append(v)
            return dist
        corners = [u for u in network if len(network[u]) == 2]
        da = bfs(corners[0])
        b = min(corners[1:], key=da.get)
        db, w = bfs(b), da[b]
        pos = {u: ((da[u] + db[u] - w) // 2, (da[u] - db[u] + w) // 2) for u in network}
        # the corner choice fixes the grid only up to rotation/reflection, so try all 8 orientations
        (i, (x, y)), *_ = anchors.items()
        for sw in (0, 1):
            for sx in (1, -1):
                for sy in (1, -1):
                    f = lambda j: (sx * pos[j][sw], sy * pos[j][1 - sw])
                    a, b = x - f(i)[0], y - f(i)[1]
                    if all((a + f(j)[0], b + f(j)[1]) == xy for j, xy in anchors.items()):
                        return a + f(target)[0], b + f(target)[1]
        raise ValueError("anchors fit no orientation")

if __name__ == "__main__":
    d6 = D6()

    print("Part 1")

    tfile = 'input/toyin.txt'
    tnet = d6.parse_input(tfile)
    ctr_tnet = d6.find_center(tnet)
    print(f"Center of {tfile}: {ctr_tnet}")

    p1file = 'input/p1.txt'
    p1net = d6.parse_input(p1file)
    ctr_p1 = d6.find_center(p1net)
    print(f"Center of {p1file}: {ctr_p1}")

    print("Part 2")
    print(d6.locate(tnet, {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7))
    print(d6.locate(p1net, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026))
