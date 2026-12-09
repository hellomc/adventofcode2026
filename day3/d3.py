class D3:
    def parse_input(self, fname):
        grid = []

        try:
            with open(fname, 'r') as f:
                lines = f.readlines()
                for line in lines:
                    grid.append(list(line.strip()))

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing the file {fname}.")
            raise

        return grid

    def get_trees(self, grid: list[list[str]]) -> list[str]:
        trees = []

        nrows = len(grid)
        ncols = len(grid[0])

        for x in range(nrows):
            for y in range(ncols):
                if grid[x][y] == '#':
                    trees.append((x, y))

        return trees

    def get_square(self, tree_loc: list) -> int:
        trees = {(r,c) for r, c in tree_loc}
        max_row = max((r for r, _ in trees), default=0)
        max_col = max((c for _, c in trees), default=0)
        square_count = 0

        for x, y in trees:
            max_size = min(max_row - x, max_col - y)
            
            for size in range(1, max_size + 1):
                if ((x, y + size) in tree_loc                   # bottom-left
                    and (x + size, y) in tree_loc               # top-right
                    and (x + size, y + size) in tree_loc):      # top-bottom
                    square_count += 1

        return square_count

    def get_total_sq(self, fname: str) -> None:
        grid_txt = fname[6:-4]
        grid = d3.parse_input(fname)
        trees = d3.get_trees(grid)
        count_squares = d3.get_square(trees)

        print(f"Total Num of Squares in {grid_txt}: {count_squares}")

        return None

if __name__ == "__main__":
    d3 = D3()
    # Part 1

    toy_1a = 'input/toy_1a.txt'
    toy_1b = 'input/toy_1b.txt'
    toy_1c = 'input/toy_1c.txt'
    toy_2a = 'input/toy_2a.txt'
    toy_2b = 'input/toy_2b.txt'
    toy_2c = 'input/toy_2c.txt'
    toy_2d = 'input/toy_2d.txt'
    toy_5 = 'input/toy_5.txt'
    toy_30 = 'input/toy_30.txt'

    p1 = 'input/p1.txt'
    
    print("Part 1")
    d3.get_total_sq(toy_1a)
    d3.get_total_sq(toy_1b)
    d3.get_total_sq(toy_1c)
    d3.get_total_sq(toy_2a)
    d3.get_total_sq(toy_2b)
    d3.get_total_sq(toy_2c)
    d3.get_total_sq(toy_2d)
    d3.get_total_sq(toy_5)
    d3.get_total_sq(toy_30)

    d3.get_total_sq(p1)