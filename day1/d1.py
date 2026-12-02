from collections import Counter

class D1:

    def parse_input(self, fname: str) -> list:
        try:
            ids = []
            with open(fname, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    ids.append(int(line.strip()))
        
        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing the file {fname}.")
            raise
        
        return ids
    
    def top_frequent(self, ids: list[int], n: int, top: bool) -> list:
        top_ids = []

        count_ids = Counter(ids)
        sorted_count = None
        
        if top: # get in descending order: highest to lowest
            sorted_count = count_ids.most_common()
        else: # get in ascending order: lowest to highest
            sorted_count = count_ids.most_common()[::-1]

        for i in range(0, n):
            top_ids.append(sorted_count[i][0])

        return top_ids
    
    def product_frequent(self, ids: list) -> int:
        product = 1

        for value in ids:
            product *= value

        return product

    def solve(self, label: str, fname: str, n: int, top: bool) -> None:
        all_ids = self.parse_input(fname)
        top_ids = self.top_frequent(all_ids, n, top)
        product = self.product_frequent(top_ids)
        rank = "top" if top else "bottom"
        print(f"{label} Answer: {product}\nFrom {rank} {n} IDs: {top_ids} based on {(fname[6:])}.\n")

if __name__ == "__main__":
    n = 3
    ftoy = 'input/toy.txt'
    f1 = 'input/p1.txt'
    d1 = D1()

    # Part 1 most frequent IDs
    print("*** Part 1 ***")
    d1.solve("Toy", ftoy, n, True)
    d1.solve("P1", f1, n, True)

    # Part 2 least frequent IDs, still using original files
    print("*** Part 2 ***")
    d1.solve("Toy", ftoy, n, False)
    d1.solve("P2", f1, n, False)