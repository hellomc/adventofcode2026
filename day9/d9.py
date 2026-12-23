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

    def get_traces(self, in_grid: list[str]) -> list[str]:
        m = len(in_grid)
        n = len(in_grid[0])

        new_grid = []
        for x in range(m):
            row = []
            for y in range(n):
                row.append('.')
            new_grid.append(row)

        directions = {
            'up': (-1, 0),
            'right': (0, 1),
            'down': (1, 0),
            'left': (0, -1)
        }

        traces = {
            '|': {'up', 'down'},
            '-': {'left', 'right'},
            'F': {'down', 'right'},
            '7': {'down', 'left'},
            'L': {'up', 'right'},
            'J': {'up', 'left'}
        }

        for x in range(m):
            for y in range(n):
                if in_grid[x][y] != '.': 
                    new_grid[x][y] = in_grid[x][y]
                    continue
                if in_grid[x][y] == ".":
                    print(f"OG Cell: [{x}][{y}] {in_grid[x][y]}")
                    movement = 0
                    path = set()
                    # up, right, down, left
                    for key in directions:
                        new_x = x + directions[key][0]
                        new_y = y + directions[key][1]
                        if 0 <= new_x < m and 0 <= new_y < n:
                            print(f"{key}: {new_x} {new_y} {in_grid[new_x][new_y]}")
                            if in_grid[new_x][new_y] != "#":
                                movement += 1
                                path.add(key)
                if movement <= 2:
                    print(path)
                    print("Figure out trace")
                    for key, value in traces.items():
                        if value == path:
                            trace = key
                            print(trace)
                            new_grid[x][y] = trace
                else:
                    new_grid[x][y] = '.'

        for line in new_grid:
            print(line)

        return new_grid 
    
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

    tfile_in = 'input/toy_in.txt'
    tfile_out = 'input/toy_out.txt'

    toy_in_grid = d9.parse_input(tfile_in)
    for line in toy_in_grid:
        print(line)

    toy_print_grid = d9.get_traces(toy_in_grid)

    print("\n\n")

    toy_out_grid = d9.parse_input(tfile_out)
    for line in toy_out_grid:
        print(line)
    toy_out_microsec = d9.get_microsec(toy_out_grid)
    print(f"{toy_out_microsec} microseconds total to print")