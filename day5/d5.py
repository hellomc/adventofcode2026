from itertools import chain, permutations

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

    def get_buttons(self, my_buttons: list[str]) -> None:
        n = len(my_buttons)

        index_perms = chain.from_iterable(
            permutations(range(n), r) for r in range(min(n + 1, 4))
        )

        # get actual values at index
        value_perms = [[my_buttons[i] for i in p] for p in index_perms]

        print(value_perms)

    def get_operation(self, current_value: int, single_button: str) -> int or None:
        value = 

if __name__ == "__main__":

    tfile = 'input/toy1.txt'
    start_value = 0

    d5 = D5()
    buttons = d5.parse_input(tfile)
    print(buttons)
    d5.get_buttons(buttons)