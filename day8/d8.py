from math import isqrt


class D8:
    def parse_input(self, fname):
        try:
            pwd_info = {}
            with open(fname, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    parts = (line.strip().split(": "))
                    pwd_info[parts[0]] = parts[1]

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing teh file {fname}.")
            raise

        return pwd_info

    def get_pwd(self, pwd_info: dict) -> str:
        pwd = ""

        steps = 1
        idx_alpha = 0
        seed = pwd_info['Seed']
        idx_start = int(pwd_info['Password start'])
        n = int(pwd_info['Password length'])
        idx_end = idx_start + n
        # print(idx_end)

        phrase = seed
        while len(phrase) < idx_end:
            add_letters = phrase[idx_alpha:idx_alpha+steps]
            # print(add_letters)
            phrase = phrase + add_letters[::-1]
            # print(phrase)
            steps += 1
            idx_alpha += 1

        pwd = phrase[idx_start-1:idx_end-1]
        
        return pwd

    def get_pwd_ext(self, pwd_info: dict, ext_value: int) -> str:
        seed = pwd_info['Seed']
        start = int(pwd_info['Password start']) + ext_value
        n = int(pwd_info['Password length'])

        def char_at(i):
            # Step k appends k chars: block k starts at len(seed) + k(k-1)/2 and
            # is reversed phrase[k-1 : 2k-1], so its j-th char is phrase[2k-2-j].
            # That index is far smaller than i, so this ends in ~log log(i) hops.
            while i >= len(seed):
                m = i - len(seed)
                k = (1 + isqrt(1 + 8 * m)) // 2
                i = 2 * k - 2 - (m - k * (k - 1) // 2)
            return seed[i]

        return ''.join(char_at(i) for i in range(start - 1, start - 1 + n))


if __name__ == "__main__":
    d8 = D8()

    tfile = 'input/toy.txt'
    tpwd_info = d8.parse_input(tfile)
    tpwd = d8.get_pwd(tpwd_info)
    print(f"Toy Password: {tpwd}")

    p1file = 'input/p1.txt'
    p1pwd_info = d8.parse_input(p1file)
    p1pwd = d8.get_pwd(p1pwd_info)
    print(f"Part 1 Password: {p1pwd}")

    ext_value = 100000000000000
    t2pwd = d8.get_pwd_ext(tpwd_info, ext_value)
    print(f"Part 2 Toy Password: {t2pwd}")
    p2pwd = d8.get_pwd_ext(p1pwd_info, ext_value)
    print(f"Part 2 Password: {p2pwd}")