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