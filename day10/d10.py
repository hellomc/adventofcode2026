import heapq
from collections import deque

class D10:
    def parse_input(self, fname):
        try:
            grids = []
            with open(fname, 'r') as file:
                maps = file.read().strip().split("\n\n")

            for map in maps:
                grid = [list(line) for line in map.splitlines()]
                grids.append(grid)

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing teh file {fname}.")
            raise

        return grids

    def get_shortest_path(self, grid: list[str]) -> None:
        m = len(grid)
        n = len(grid[0])
        results = {}

        # up, left, down, right
        directions = [(-1, 0, 'U'), (0, -1, 'L'), (1, 0, 'D'), (0, 1, 'R')]

        for x in range(m):
            for y in range(n):
                if grid[x][y] == '@':
                    queue = deque([((x, y), [])])
                    visited = {(x, y)}

                    while queue:
                        (cx, cy), path = queue.popleft()

                        if grid[cx][cy] == 'S':
                            results[(x, y)] = "".join(path), len("".join(path))
                            break

                        for dx, dy, step in directions:
                            nx, ny = cx + dx, cy + dy
                            if (
                                0 <= nx < m
                                and 0 <= ny < n
                                and (nx, ny) not in visited
                                and grid[nx][ny] != '#'  
                            ):
                                visited.add((nx, ny))
                                queue.append(((nx, ny), path + [step]))
        
        # results dictionary, key is starting point @ robot, values are directions, len(directions)
        steps = 0
        for key, values in results.items():
            steps += values[1]

        return steps

    def get_broadcast_path(self, grid):
        m = len(grid)
        n = len(grid[0])
        starts = []
        goals = set()

        for x in range(m):
            for y in range(n):
                if grid[x][y] == '@':
                    starts.append((x, y))
                elif grid[x][y] == 'S':
                    goals.add((x, y))

        # h = farthest any robot is from its nearest shelter (multi-source BFS).
        # Admissible and consistent: every instruction moves each robot at most 1 cell.
        dist = {g: 0 for g in goals}
        bfs = deque(goals)
        while bfs:
            x, y = bfs.popleft()
            for dx, dy in ((-1, 0), (0, -1), (1, 0), (0, 1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] != '#' and (nx, ny) not in dist:
                    dist[(nx, ny)] = dist[(x, y)] + 1
                    bfs.append((nx, ny))

        def h(positions):
            return max(dist.get(p, float('inf')) for p in positions)

        initial_state = tuple(sorted(starts))
        # heap entries: (f, g, positions, path)
        queue = [(h(initial_state), 0, initial_state, "")]
        visited = {initial_state}
        # up, left, down, right
        directions = [(-1, 0, 'U'), (0, -1, 'L'), (1, 0, 'D'), (0, 1, 'R')]

        while queue:
            _, g, positions, path = heapq.heappop(queue)

            if len(set(positions)) == len(starts) and all(pos in goals for pos in positions):
                return path

            for dx, dy, step in directions:
                next_positions = []
                for x, y in positions:
                    nx = x + dx
                    ny = y + dy
                    if (
                        0 <= nx < m
                        and 0 <= ny < n
                        and grid[nx][ny] != '#'
                    ):
                        next_positions.append((nx, ny))
                    else:
                        next_positions.append((x, y))

                state = tuple(sorted(next_positions))
                if state not in visited and h(state) != float('inf'):
                    visited.add(state)
                    heapq.heappush(queue, (g + 1 + h(state), g + 1, state, path + step))

        return None



if __name__ == "__main__":
    d10 = D10()

    tfile = 'input/toy.txt'
    grids = d10.parse_input(tfile)
    product = 1
    for grid in grids:
        # print("Grid:")
        # for row in grid:
        #     print(row)
        steps = d10.get_shortest_path(grid)
        product *= steps

    assert(product) == 48384
    print(f"{product} product of minimum instructions for each region")


    p1_file = 'input/p1.txt'
    p1_grids = d10.parse_input(p1_file)
    p1_product = 1
    for p1_grid in p1_grids:
        steps = d10.get_shortest_path(p1_grid)
        p1_product *= steps
    print(f"{p1_product} product of minimum instructions for each region")

    toy_broadcast_product = 1
    for g in grids:
        broadcast_path = d10.get_broadcast_path(g)
        print(broadcast_path)
        print(len(broadcast_path))
        toy_broadcast_product *= len(broadcast_path)
    assert(toy_broadcast_product) == (21 * 16 * 34)
    print(f"{toy_broadcast_product} product of minimum broadcast instructions")

    p2_product = 1
    for p1_grid in p1_grids:
        broadcast_path = d10.get_broadcast_path(p1_grid)
        print(broadcast_path)
        steps = len(broadcast_path)
        print(steps)
        p2_product *= steps
    print(f"{p2_product} product of minimum broadcast instructions")