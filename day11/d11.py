class D11:
    def parse_input(self, fname):
        try:
            ix = []
            with open(fname, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    ix.append(line.strip())

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing teh file {fname}.")
            raise

        return ix

    def get_acc(self, instructions: list[str], acc: int) -> int:
        reg = acc
        for line in instructions:
            if '<' in line:
                parts = line.split()
                if reg < int(parts[-1]):
                    if '+' in line:
                        reg = reg + int(parts[4])
                    elif '-' in line:
                        reg = int(parts[2]) - reg
                else: continue
            elif '>' in line:
                parts = line.split()
                if reg > int(parts[-1]):
                    if '+' in line:
                        reg = reg + int(parts[4])
                    elif '-' in line:
                        reg = int(parts[2]) - reg
                else: continue
            elif '+' in line:
                parts = line.split()
                reg = reg + int(parts[4])
            elif '-' in line:
                parts = line.split()
                reg = int(parts[2]) - reg

        return reg

    def get_locations(self, instructions: list[str], item: int) -> list[tuple[int, int]]:
        # work backwards over inclusive (lo, hi) ranges, far too many IDs to track one by one
        inf = float('inf')
        ranges = [(item, item)]
        for line in reversed(instructions):
            parts = line.split()
            clo, chi = -inf, inf  # values for which the line runs
            if '<' in parts:
                chi = int(parts[-1]) - 1
            elif '>' in parts:
                clo = int(parts[-1]) + 1

            prev = []
            for lo, hi in ranges:
                if '+' in parts:
                    a, b = lo - int(parts[4]), hi - int(parts[4])
                else:
                    a, b = int(parts[2]) - hi, int(parts[2]) - lo
                prev.append((max(a, clo), min(b, chi)))        # line ran
                prev.append((lo, min(hi, clo - 1)))            # skipped, below condition
                prev.append((max(lo, chi + 1), hi))            # skipped, above condition

            ranges = []
            for lo, hi in sorted(r for r in prev if r[0] <= r[1]):
                if ranges and lo <= ranges[-1][1] + 1:
                    ranges[-1] = (ranges[-1][0], max(hi, ranges[-1][1]))
                else:
                    ranges.append((lo, hi))

        return ranges

if __name__ == "__main__":
    d11 = D11()

    tfile = 'input/toy.txt'
    tix = d11.parse_input(tfile)
    tacc = d11.get_acc(tix, 2026)
    print(tacc)

    p1file = 'input/p1.txt'
    p1_ix = d11.parse_input(p1file)
    p1_acc = d11.get_acc(p1_ix, 2026)
    print(p1_acc)

    toy_ids = [x for lo, hi in d11.get_locations(tix, 2026) for x in range(lo, hi + 1)]
    assert toy_ids == [
        412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
        448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
        478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507
    ]

    p1_ranges = d11.get_locations(p1_ix, 2026)
    assert all(d11.get_acc(p1_ix, x) == 2026 for r in p1_ranges for x in r)
    print(len(p1_ranges), "ranges,", sum(hi - lo + 1 for lo, hi in p1_ranges), "IDs")
    print("sum:", sum((lo + hi) * (hi - lo + 1) // 2 for lo, hi in p1_ranges))
    print("min/max:", p1_ranges[0][0], p1_ranges[-1][1])
    print(p1_ranges[:10])
