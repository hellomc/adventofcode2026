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