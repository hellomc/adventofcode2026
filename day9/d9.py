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

        directions = {
            'up': (-1, 0),
            'right': (0, 1),
            'down': (1, 0),
            'left': (0, -1)
        }
        opposite = {'up': 'down', 'down': 'up', 'left': 'right', 'right': 'left'}

        traces = {
            '|': {'up', 'down'},
            '-': {'left', 'right'},
            'F': {'down', 'right'},
            '7': {'down', 'left'},
            'L': {'up', 'right'},
            'J': {'up', 'left'}
        }
        name_of = {frozenset(v): k for k, v in traces.items()}

        # Settling a tile can force or rule out its neighbors, so rescan until nothing changes.
        changed = True
        while changed:
            changed = False
            for x in range(m):
                for y in range(n):
                    if grid[x][y] != '.':
                        continue
                    allowed, forced = set(), set()  # sides that may / must connect
                    for key, (dx, dy) in directions.items():
                        nx, ny = x + dx, y + dy
                        if not (0 <= nx < m and 0 <= ny < n):
                            continue
                        nb = grid[nx][ny]
                        if nb == '.':
                            allowed.add(key)
                        elif nb in traces and opposite[key] in traces[nb]:
                            allowed.add(key)
                            forced.add(key)
                    chosen = forced if len(forced) == 2 else allowed
                    if len(chosen) == 2:
                        grid[x][y] = name_of[frozenset(chosen)]
                        changed = True

        grid = ["".join(row) for row in grid]

        return grid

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