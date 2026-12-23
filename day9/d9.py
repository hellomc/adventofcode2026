from itertools import combinations

DIRS = {'up': (-1, 0), 'right': (0, 1), 'down': (1, 0), 'left': (0, -1)}
OPP = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}
TRACES = {
    '|': {'up', 'down'},
    '-': {'left', 'right'},
    'F': {'down', 'right'},
    '7': {'down', 'left'},
    'L': {'up', 'right'},
    'J': {'up', 'left'}
}
NAME_OF = {frozenset(v): k for k, v in TRACES.items()}


class D9:
    def parse_input(self, fname):
        try:
            grid = []
            with open(fname, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    grid.append(line.strip())

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing teh file {fname}.")
            raise

        return grid

    def get_traces(self, in_grid: list[str]) -> list[list[str]]:
        m, n = len(in_grid), len(in_grid[0])
        grid = [list(row) for row in in_grid]

        # Settling a tile can force or rule out its neighbors, so rescan until nothing changes.
        changed = True
        while changed:
            changed = False
            for x in range(m):
                for y in range(n):
                    if grid[x][y] != '.':
                        continue
                    allowed, forced = set(), set()  # sides that may / must connect
                    for key, (dx, dy) in DIRS.items():
                        nx, ny = x + dx, y + dy
                        if not (0 <= nx < m and 0 <= ny < n):
                            continue
                        nb = grid[nx][ny]
                        if nb == '.':
                            allowed.add(key)
                        elif nb in TRACES and OPP[key] in TRACES[nb]:
                            allowed.add(key)
                            forced.add(key)
                    chosen = forced if len(forced) == 2 else allowed
                    if len(chosen) == 2:
                        grid[x][y] = NAME_OF[frozenset(chosen)]
                        changed = True

        grid = ["".join(row) for row in grid]

        return grid

    def complete_circuit(self, in_grid: list[str]) -> list[str]:
        """Settle every remaining '.' so all non-'#' tiles form one closed loop.

        After get_traces, the fixed traces form chains and the leftover '.' tiles form small
        independent clusters. Each cluster is a switch: it has a few valid fillings, and each
        filling joins some chain ends. Pick one filling per cluster so the chains close into
        exactly one loop, rejecting any pick that closes a smaller loop early.
        """
        grid = [list(row) for row in self.get_traces(in_grid)]
        m, n = len(grid), len(grid[0])
        dots = {(x, y) for x in range(m) for y in range(n) if grid[x][y] == '.'}
        if not dots:
            return [''.join(row) for row in grid]

        def step(p, k):
            return p[0] + DIRS[k][0], p[1] + DIRS[k][1]

        def inside(p):
            return 0 <= p[0] < m and 0 <= p[1] < n

        # 1. clusters of connected '.' tiles
        clusters, seen = [], set()
        for start in sorted(dots):
            if start in seen:
                continue
            stack, cluster = [start], []
            seen.add(start)
            while stack:
                p = stack.pop()
                cluster.append(p)
                for k in DIRS:
                    q = step(p, k)
                    if q in dots and q not in seen:
                        seen.add(q)
                        stack.append(q)
            clusters.append(sorted(cluster))

        # 2. fixed chains: a port is (fixed tile, side facing a '.' tile); each chain has two ports
        chain_of, n_chains = {}, 0
        for x in range(m):
            for y in range(n):
                for k in TRACES.get(grid[x][y], ()):
                    port = ((x, y), k)
                    if step((x, y), k) not in dots or port in chain_of:
                        continue
                    cur, out = (x, y), (TRACES[grid[x][y]] - {k}).pop()
                    while step(cur, out) not in dots:
                        cur = step(cur, out)
                        out = (TRACES[grid[cur[0]][cur[1]]] - {OPP[out]}).pop()
                    chain_of[port] = chain_of[(cur, out)] = n_chains
                    n_chains += 1

        # 3. every valid filling of a cluster, as the chain joins it makes
        def fillings(cluster):
            members = set(cluster)
            options = {}
            for p in cluster:
                forced = set()
                ok = []
                for k in DIRS:
                    q = step(p, k)
                    if q not in members and inside(q) and OPP[k] in TRACES.get(grid[q[0]][q[1]], ()):
                        forced.add(k)
                for pair in combinations(DIRS, 2):
                    if forced <= set(pair) and all(
                            inside(step(p, k)) and grid[step(p, k)[0]][step(p, k)[1]] != '#'
                            and (step(p, k) in members
                                 or OPP[k] in TRACES.get(grid[step(p, k)[0]][step(p, k)[1]], ()))
                            for k in pair):
                        ok.append(frozenset(pair))
                options[p] = ok

            found, chosen = [], {}

            def fits(p, sides):  # both tiles must agree on every shared edge
                return all((OPP[k] in chosen[q]) == (k in sides)
                           for k in DIRS for q in [step(p, k)] if q in chosen)

            def fill(i):
                if i == len(cluster):
                    found.append(dict(chosen))
                    return
                for sides in options[cluster[i]]:
                    if fits(cluster[i], sides):
                        chosen[cluster[i]] = sides
                        fill(i + 1)
                        del chosen[cluster[i]]

            fill(0)

            result = []
            for f in found:
                joins, used = [], set()
                for p in cluster:  # follow each path in from a fixed port
                    for k in f[p]:
                        q = step(p, k)
                        if q in members or p in used:
                            continue
                        used.add(p)
                        a, cur, came = (q, OPP[k]), p, k
                        while True:
                            used.add(cur)
                            out = next(iter(f[cur] - {came}))
                            nxt = step(cur, out)
                            if nxt not in members:
                                joins.append((chain_of[a], chain_of[(nxt, OPP[out])]))
                                break
                            cur, came = nxt, OPP[out]
                if len(used) == len(cluster):  # otherwise some tiles form a closed loop of their own
                    result.append((f, joins))
            return result

        domains = [fillings(c) for c in clusters]

        # 4. union-find over chains; joining a chain group to itself closes a loop
        def root(par, a):
            while par[a] != a:
                a = par[a]
            return a

        def closes_early(par, size, joins):
            moved, grown = {}, {}
            for a, b in joins:
                ra, rb = root(par, a), root(par, b)
                while ra in moved:
                    ra = moved[ra]
                while rb in moved:
                    rb = moved[rb]
                if ra == rb:
                    if grown.get(ra, size[ra]) != n_chains:
                        return True
                else:
                    moved[ra] = rb
                    grown[rb] = grown.get(ra, size[ra]) + grown.get(rb, size[rb])
            return False

        def solve(par, size, domains, picked):
            domains = [d if i in picked else [o for o in d if not closes_early(par, size, o[1])]
                       for i, d in enumerate(domains)]
            todo = [i for i in range(len(domains)) if i not in picked]
            if not todo:
                return picked
            i = min(todo, key=lambda j: len(domains[j]))
            for filling, joins in domains[i]:
                par2, size2 = par[:], size[:]
                for a, b in joins:
                    ra, rb = root(par2, a), root(par2, b)
                    if ra != rb:
                        par2[ra] = rb
                        size2[rb] += size2[ra]
                done = solve(par2, size2, domains, {**picked, i: filling})
                if done:
                    return done
            return None

        picked = solve(list(range(n_chains)), [1] * n_chains, domains, {})
        if not picked:
            raise ValueError("No single closed circuit fits this board")
        for filling in picked.values():
            for (x, y), sides in filling.items():
                grid[x][y] = NAME_OF[sides]
        return [''.join(row) for row in grid]

    def get_microsec(self, out_grid: list[str]) -> int:
        base_print = {
            '#': 0,
            '.': 0,
            '|': 2,
            '-': 3,
            'F': 5,
            '7': 7,
            'L': 11,
            'J': 13
        }

        m = len(out_grid)
        n = len(out_grid[0])
        total_time = 0
        base_time = 0

        for x in range(m):
            for y in range(n):
                if out_grid[x][y] == '#' or out_grid[x][y] == '.': continue
                if out_grid[x][y] == '|':
                    base_time = base_print['|']
                elif out_grid[x][y] == '-':
                    base_time = base_print['-']
                elif out_grid[x][y] == 'F':
                    base_time = base_print['F']
                elif out_grid[x][y] == '7':
                    base_time = base_print['7']
                elif out_grid[x][y] == 'L':
                    base_time = base_print['L']
                elif out_grid[x][y] == 'J':
                    base_time = base_print['J']
                total_time += base_time * (1 + (1*(x)) + (1000*(y)))

        return total_time

if __name__ == "__main__":
    d9 = D9()

    # Toy File
    tfile_in = 'input/toy_in.txt'
    tfile_out = 'input/toy_out.txt'

    toy_in_grid = d9.parse_input(tfile_in)
    for line in toy_in_grid:
        print(line)

    print("\n\n")

    toy_print_grid = d9.get_traces(toy_in_grid)
    for line in toy_print_grid:
        print(line)

    print("\n\n")

    toy_out_grid = d9.parse_input(tfile_out)
    for line in toy_out_grid:
        print(line)
    toy_out_microsec = d9.get_microsec(toy_out_grid)
    print(f"{toy_out_microsec} microseconds total to print")

    toy_out_microsec = d9.get_microsec(toy_print_grid)
    print(f"{toy_out_microsec} microseconds total to print")

    # Toy File Large
    tfile_large_in = 'input/toy_large_in.txt'
    tfile_large_out = 'input/toy_large_out.txt'
    tlarge_grid = d9.parse_input(tfile_large_in)
    tlarge_grid_out = d9.parse_input(tfile_large_out)
    tlarge_print_grid = d9.get_traces(tlarge_grid)
    print(f"Toy Large Example\n")
    for row in tlarge_print_grid:
        print(row)
    assert(tlarge_print_grid) == tlarge_grid_out
    tlarge_microsec = d9.get_microsec(tlarge_print_grid)
    print(f"{tlarge_microsec} microseconds total to print")

    # Part 1
    p1_file = 'input/p1.txt'
    p1_grid = d9.parse_input(p1_file)
    p1_print_grid = d9.get_traces(p1_grid)
    p1_microsec = d9.get_microsec(p1_print_grid)
    print(f"{p1_microsec} microseconds total to print")

    # Part 2

    toy_complete_grid = d9.complete_circuit(toy_print_grid)
    toy_complete_microsec = d9.get_microsec(toy_complete_grid)
    assert(toy_complete_microsec) == 662985
    print(f"{toy_complete_microsec} microseconds total to print")

    toy_large_complete_grid = d9.complete_circuit(tlarge_print_grid)
    toy_large_complete_microsec = d9.get_microsec(toy_large_complete_grid)
    assert(toy_large_complete_microsec) == 2663193
    print(f"{toy_large_complete_microsec} microseconds total to print")

    p1_complete_grid = d9.complete_circuit(p1_print_grid)
    p1_complete_microsec = d9.get_microsec(p1_complete_grid)
    print(f"{p1_complete_microsec} microseconds total to print")