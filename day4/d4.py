class D4:
    def parse_input(self, fname):
        try:
            barcode_ids = []
            with open(fname, 'r') as file:
                 lines = file.readlines()
                 for line in lines:
                      barcode_ids.append(line.strip())

        except FileNotFoundError:
                print(f"File {fname} not found.")
                raise
        except ValueError:
            print(f"Error processing the file {fname}.")
            raise

        return barcode_ids

    def fits_period(self, barcode: str, period: int) -> bool:
        # each slot (position % period) may hold only one known letter
        slots = {}

        for i, color in enumerate(barcode):
            if color == '?':
                continue

            slot = i % period
            if slot in slots and slots[slot] != color:
                return False
            slots[slot] = color

        return True

    def min_period(self, barcode: str) -> int:
        for period in range(1, len(barcode) + 1):
            if self.fits_period(barcode, period):
                return period

        return 1  # empty barcode

    def part1(self, barcodes: list[str]) -> int:
        total = 0

        for barcode in barcodes:
            total += self.min_period(barcode)

        return total

    def part2(self, barcodes: list[str]) -> int:
        # all lines joined into one long barcode
        return self.min_period(''.join(barcodes))

if __name__ == "__main__":
    d4 = D4()

    toy = d4.parse_input('input/toy.txt')
    periods = []
    for barcode in toy:
        periods.append(d4.min_period(barcode))
    assert periods == [3, 2, 5, 4, 1, 1]
    assert d4.part1(toy) == 16

    toy2 = d4.parse_input('input/toy2.txt')
    assert d4.part2(toy2) == 16

    barcodes = d4.parse_input('input/p1.txt')
    print(d4.part1(barcodes))
    print(d4.part2(barcodes))
