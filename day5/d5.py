from itertools import chain, product

class D5:
    def parse_input(self, fname):
        try:
            buttons = []
            with open(fname, 'r') as file:
                line = file.readline()
                in_buttons = line.split()
                for button in in_buttons:
                    buttons.append(button)

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing the file {fname}.")
            raise
        
        return buttons

    def get_buttons(self, my_buttons: list[str]) -> list[str]:
        n = len(my_buttons)
        
        index_perms = chain.from_iterable(
            product(range(n), repeat=r) for r in range(min(n + 1, 4))
        )

        # get actual values at index
        value_perms = [[my_buttons[i] for i in p] for p in index_perms]

        return value_perms

    def get_operation(self, current_value: int, single_button: str) -> int:
        value = current_value

        rules = [
            (lambda s: "->" in s, lambda s: self.replace_digits(value, single_button)),
            (lambda s: "*" in s, lambda s: self.multiply_digits(value, single_button)),
            (lambda s: "/" in s, lambda s: self.divide_digits(value, single_button)),
            (lambda s: "oct" in s, lambda s: self.convert2_oct(value)),
            (lambda s: "bksp" in s, lambda s: self.bksp(value)),
            (lambda s: any(c.isdigit() for c in s), lambda s: self.append_digit(value, single_button)),
        ]

        for condition, action in rules:
            if condition(single_button):
                return action(single_button)

        return value

    def replace_digits(self, current_value: int, my_button: str) -> int:
        str_value = str(current_value)
        orig_value = my_button[1]
        new_value = my_button[-2]

        replacement = str_value.replace(orig_value, new_value)
        new_value = int(replacement)

        return new_value

    def multiply_digits(self, current_value: int, my_button: str) -> int:
        if current_value == 0:
            new_value = 0
        else:
            multiplier = int(my_button[2])
            new_value = current_value * multiplier

        return new_value

    def divide_digits(self, current_value: int, my_button: str) -> int:
        if current_value == 0:
            new_value = 0
        else:
            divisor = int(my_button[2])

            new_value = current_value // divisor

        return new_value

    def convert2_oct(self, current_value: int) -> int:
        new_value = None
        
        if current_value < 0:
            new_value = "-" + oct(abs(current_value))[2:]
        new_value = oct(current_value)[2:]

        return int(new_value)

    def bksp(self, current_value: int) -> int:
        new_value = None
        str_value = str(current_value)
        if len(str_value) > 1:
            new_value = int(str_value[:-1])
        else:
            new_value = 0

        return new_value

    def append_digit(self, current_value: int, my_button: str) -> int:
        str_value = str(current_value)
        new_digit = int(my_button[1])

        if current_value == 0:
            new_value = new_digit
        else:
            str_value += str(new_digit)
            new_value = int(str_value)

        return new_value
        

if __name__ == "__main__":

    tfile = 'input/toy1.txt'
    start_value = 0

    d5 = D5()
    buttons = d5.parse_input(tfile)
    print(buttons)
    my_combos = d5.get_buttons(buttons)

    reached = set()  # each reachable number counts once, however many sequences make it
    for group in my_combos:
        start_value = 0
        for button in group:
            start_value = d5.get_operation(start_value, button)
        reached.add(start_value)

    print(f"Part 1 Toy Answer: {sum(reached)}")


    p1file = 'input/p1.txt'
    p1_buttons = d5.parse_input(p1file)
    p1_combos = d5.get_buttons(p1_buttons)
    distinct_vals = set()
    for group in p1_combos:
        start_value = 0
        for button in group:
            start_value = d5.get_operation(start_value, button)
        distinct_vals.add(start_value)

    print(f"Part 1 Answer: {sum(distinct_vals)}")

def reachable(d5, buttons, limit=9999):
    # BFS over values; a press that would exceed 4 digits does nothing
    seen, todo = {0}, [0]
    while todo:
        v = todo.pop()
        for b in buttons:
            n = d5.get_operation(v, b)
            if n <= limit and n not in seen:
                seen.add(n)
                todo.append(n)
    return seen

toy = reachable(d5, d5.parse_input(tfile))
assert sum(toy) == 35332647, sum(toy)
print(f"Part 2 Toy Answer: {sum(toy)}")
print(f"Part 2 Answer: {sum(reachable(d5, p1_buttons))}")
