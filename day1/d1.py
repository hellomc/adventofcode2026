from collections import Counter

class D1:
    # def __init__(self):
    #     self.ids = []

    def parse_input(self, fname: str) -> list:
        try:
            ids = []
            with open(fname, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    ids.append(int(line.strip()))
        
        except FileNotFoundError:
            print(f"File {fname} not found.")
        except ValueError:
            print(f"Error processing the file {fname}.")
        
        return ids
    
    def top_frequent(self, input: list, n: int, top: bool) -> list:
        top_ids = []

        count_ids = Counter(input)
        sorted_count = None
        
        if top: # get in descending order: highest to lowest
            sorted_count = count_ids.most_common()
        else: # get in ascending order: lowest to highest
            sorted_count = count_ids.most_common()[::-1]

        for i in range(0, n):
            top_ids.append(sorted_count[i][0])

        return top_ids
    
    def product_frequent(self, input: list) -> int:
        product = 1

        for value in input:
            product *= value

        return product

if __name__ == "__main__":
    n = 3

    # Part 1
    top_flag = True
    
    # Toy
    ftoy = 'input/toy.txt'
    
    t1 = D1()
    all_ids = t1.parse_input(ftoy)
    top_ids = t1.top_frequent(all_ids, n, top_flag)
    product = t1.product_frequent(top_ids)
    print(f"Toy Answer: {product}\nFrom top {n} IDs: {top_ids} based on {(ftoy[6:])}.\n")

    # P1
    f1 = 'input/p1.txt'
    p1 = D1()
    all_ids = p1.parse_input(f1)
    top_ids = p1.top_frequent(all_ids, n, top_flag)
    product = p1.product_frequent(top_ids)
    print(f"P1 Answer: {product}\nFrom top {n} IDs: {top_ids} based on {(f1[6:])}.\n")

    # Part 2
    top_flag = False

    # Toy # Still using original toy file
    t2 = D1()
    all_ids = t2.parse_input(ftoy)
    top_ids = t2.top_frequent(all_ids, n, top_flag)
    product = t2.product_frequent(top_ids)
    print(f"Toy Answer: {product}\nFrom bottom {n} IDs: {top_ids} based on {(ftoy[6:])}.\n")

    # P2 Still using original f1 file
    p2 = D1()
    all_ids = p2.parse_input(f1)
    top_ids = p2.top_frequent(all_ids, n, top_flag)
    product = p2.product_frequent(top_ids)
    print(f"P2 Answer: {product}\nFrom bottom {n} IDs: {top_ids} based on {(f1[6:])}.\n")