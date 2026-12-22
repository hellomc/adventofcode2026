from fractions import Fraction as F


class D7:
    def parse_input(self, fname):
        try:
            instructions = []
            with open(fname, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    instructions.append(line.strip())


        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing teh file {fname}.")
            raise

        return instructions

    def find_shovel(self, instructions: list[str]):
        pos = {}
        pending = [line.split() for line in instructions if line.strip()]

        # Resolve whatever has its dependencies known; repeat until no progress.
        while pending and 'SHOVEL' not in pos:
            unresolved = []
            for p in pending:
                name, _, *rest = p
                if rest[0] == 'at':
                    pos[name] = tuple(map(int, rest[1].split(',')))
                elif rest[1] == 'from' and rest[2] in pos:  # "dx,dy from ID"
                    dx, dy = map(int, rest[0].split(','))
                    pos[name] = (pos[rest[2]][0] + dx, pos[rest[2]][1] + dy)
                elif rest[0] == 'between' and rest[1] in pos and rest[3] in pos:
                    (x1, y1), (x2, y2) = pos[rest[1]], pos[rest[3]]
                    pos[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
                else:
                    unresolved.append(p)
            if len(unresolved) == len(pending):
                raise ValueError(f"Cannot resolve: {unresolved}")
            pending = unresolved

        return pos['SHOVEL']

    def find_x(self, instructions: list[str]):
        # Each line is a linear equation: sum(coef * var) = (x, y).
        # Gauss-Jordan elimination uses duplicate IDs as extra constraints.
        eqs = []
        for line in instructions:
            if not line.strip():
                continue
            name, _, *rest = line.split()
            if rest[0] == 'at':
                eqs.append(({name: F(1)}, tuple(map(F, rest[1].split(',')))))
            elif rest[1] == 'from':
                eqs.append(({name: F(1), rest[2]: F(-1)}, tuple(map(F, rest[0].split(',')))))
            else:  # between: 2*name = a + b (ignores floor, results were whole numbers)
                co = {name: F(2)}
                for v in (rest[1], rest[3]):
                    co[v] = co.get(v, 0) - 1
                eqs.append((co, (F(0), F(0))))

        pivots = {}  # var -> (row, rhs), row normalised so pivot coef is 1
        for row, rhs in eqs:
            row, rhs = dict(row), list(rhs)
            for v in [v for v in row if v in pivots]:  # reduce by known pivots
                k = row[v]
                prow, prhs = pivots[v]
                for w, c in prow.items():
                    row[w] = row.get(w, 0) - k * c
                rhs = [rhs[i] - k * prhs[i] for i in (0, 1)]
            row = {v: c for v, c in row.items() if c}
            if not row:
                continue
            p = min(row)
            k = row[p]
            row = {v: c / k for v, c in row.items()}
            rhs = [r / k for r in rhs]
            for u, (urow, urhs) in pivots.items():  # keep earlier pivots reduced
                if p in urow:
                    m = urow[p]
                    for w, c in row.items():
                        urow[w] = urow.get(w, 0) - m * c
                    urow = {v: c for v, c in urow.items() if c}
                    pivots[u] = (urow, tuple(urhs[i] - m * rhs[i] for i in (0, 1)))
            pivots[p] = (row, tuple(rhs))

        row, rhs = pivots['X']
        if set(row) != {'X'}:
            raise ValueError("X is not fully determined by the instructions")
        return int(rhs[0]), int(rhs[1])


if __name__ == "__main__":
    d7 = D7()

    tfile = 'input/toy.txt'
    t_notes = d7.parse_input(tfile)
    t_coords = d7.find_shovel(t_notes)

    print(f"Part 1 Toy Shovel Coordinates {t_coords}")

    p1file = 'input/p1.txt'
    p1_notes = d7.parse_input(p1file)
    p1_coords = d7.find_shovel(p1_notes)
    print(f"Part 1 Shovel Coordinates {p1_coords}")

    p2_coords = d7.find_x(p1_notes)
    print(f"Part 2 X Coordinates {p2_coords}")