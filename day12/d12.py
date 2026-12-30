from heapq import heappop, heappush
from math import inf

class D12:
    def parse_input(self, fname):
        try:
            recursive_rooms = {}
            mundane_rooms = {}
            current_room = None
            with open(fname, 'r') as file:
                while True:
                    line = file.readline()
                    if not line:
                        break
                    current_room = line.split()[1][1]

                    file.readline()
                    grid = []
                    line = file.readline().strip()
                    while line:
                        grid.append(line)
                        line = file.readline().strip()
                    recursive_rooms[current_room] = grid

                    grid = []
                    line = file.readline().strip()
                    while line:
                        grid.append(line)
                        line = file.readline().strip()
                    mundane_rooms[current_room] = grid
                    file.readline()

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing teh file {fname}.")
            raise

        return recursive_rooms, mundane_rooms

    def dijkstra(self, start, neighbours):
        dist = {start: 0}
        queue = [(0, start)]
        while queue:
            d, node = heappop(queue)
            if d > dist[node]:
                continue
            for nxt, cost in neighbours(node):
                if d + cost < dist.get(nxt, inf):
                    dist[nxt] = d + cost
                    heappush(queue, (d + cost, nxt))
        return dist

    def mundane_distances(self, grid):
        """Steps between each pair of doors (W, E, N, S) of one mundane map."""
        size, mid = len(grid), len(grid) // 2
        doors = [(mid, 0), (mid, size - 1), (0, mid), (size - 1, mid)]

        def neighbours(cell):
            r, c = cell
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < size and 0 <= nc < size and grid[nr][nc] != '#':
                    yield (nr, nc), 1

        table = []
        for start in doors:
            dist = self.dijkstra(start, neighbours)
            table.append([dist.get(door, inf) for door in doors])
        return table

    def expanded_distances(self, template, below):
        """Door distances of a room, given those of its child rooms one level down."""
        size, mid = len(template), len(template) // 2
        doors = [(mid, 0, 0), (mid, size - 1, 1), (0, mid, 2), (size - 1, mid, 3)]
        # door -> (row step, col step, facing door in the next room)
        cross = [(0, -1, 1), (0, 1, 0), (-1, 0, 3), (1, 0, 2)]

        def neighbours(node):
            r, c, door = node
            for other, cost in enumerate(below[template[r][c]][door]):
                yield (r, c, other), cost
            dr, dc, facing = cross[door]
            if 0 <= r + dr < size and 0 <= c + dc < size:
                yield (r + dr, c + dc, facing), 1

        table = []
        for start in doors:
            dist = self.dijkstra(start, neighbours)
            table.append([dist.get(door, inf) for door in doors])
        return table

    def shortest_west_east(self, recursive_rooms, mundane_rooms, room, depth):
        table = {name: self.mundane_distances(g) for name, g in mundane_rooms.items()}
        for _ in range(depth):
            table = {name: self.expanded_distances(t, table) for name, t in recursive_rooms.items()}
        return table[room][0][1]

    def expand_recursive(self, grid: list[str], rooms: dict[str, list[str]], depth: int = 1) -> list[str]:
        if depth == 0:
            return grid
        
        new_grid = []
        
        for row in grid:
            row_subgrids = [rooms[ch] for ch in row]
            joined_band = [''.join(sub_rows) for sub_rows in zip(*row_subgrids)]

            new_grid.extend(joined_band)

        return self.expand_recursive(new_grid, rooms, depth-1)


if __name__ == "__main__":

    d12 = D12()

    toy_rec, toy_mundane = d12.parse_input('input/toy.txt')
    # 40 = number of O's in input/toy_mundane_solved.txt
    assert d12.shortest_west_east(toy_rec, toy_mundane, 'T', depth=1) == 40
    assert d12.shortest_west_east(toy_rec, toy_mundane, 'T', depth=9) == 19472200

    rec, mundane = d12.parse_input('input/p1.txt')
    first = next(iter(rec))  # the puzzle starts in the file's first room
    print(f"Part 1: {d12.shortest_west_east(rec, mundane, 'T', depth=9)}")
