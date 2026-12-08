class D2:
    def parse_input(self, fname: str) -> list[str]:
        try:
            program = []
            with open(fname, 'r') as file:
                line = file.readline().strip()
                program = list(line)
        
        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing the file {fname}.")
            raise

        return program
    
    def get_start(self, color: str, stations: list[str]) -> int:
        index = None

        for index, s in enumerate(stations):
            if s == color:
                return index
        
        return index
    
    def adjust_stations(self, start_index: int, stations: list[str]) -> list[str]:
        return stations[start_index:]

    def get_distance(self, program: list[str], path: list[str]) -> int:
        curr_pos = 0 # always starts from 'r'
        total_dist = 0
        n = len(path)

        for c in program:
            target = road.index(c)
            total_dist += (target - curr_pos - 1) % n + 1
            curr_pos = target

        return total_dist

    def get_max_program(self, program: list[str]) -> list[str]:
        new_program = []

        stations = {}
        for s in program:
            if s in stations:
                stations[s] += 1
            else:
                stations[s] = 1
        print(stations)

        for s in ['r', 'v', 'b', 'g', 'y', 'o']:
            if s in stations.keys():
                while stations[s] > 0:
                    new_program.append(s)
                    stations[s] -= 1

        print(f"{new_program}\n")

        return new_program

if __name__ == "__main__":

    # Part 1

    d2 = D2()
    road = list('roygbv')
    t1 = list('obbvb')
    t2 = list('roygbv')
    t3 = list('vbgyor')
    t4 = list('vvvvvv')

    t1dist = d2.get_distance(t1, road)
    t2dist = d2.get_distance(t2, road)
    t3dist = d2.get_distance(t3, road)
    t4dist = d2.get_distance(t4, road)

    print("Part 1")
    print("Total Distances Toy Examples")
    print(f"{t1}: {t1dist}")
    print(f"{t2}: {t2dist}")
    print(f"{t3}: {t3dist}")
    print(f"{t4}: {t4dist}")
    print("\n\n")


    f1 = 'input/p1.txt'
    p1_path = d2.parse_input(f1)
    p1dist = d2.get_distance(p1_path, road)
    print(f"Total Distance: {p1dist}\n\n")


    # Part 2

    print("Part 2")

    t5 = list('rybryb')
    t6 = list('vrvbvg')
    t7 = list('groovyyoyo')
    t8 = list('roygbvroygbvroygbv')

    t5program = d2.get_max_program(t5)
    t6program = d2.get_max_program(t6)
    t7program = d2.get_max_program(t7)
    t8program = d2.get_max_program(t8)

    t5dist = d2.get_distance(t5program, road)
    t6dist = d2.get_distance(t6program, road)
    t7dist = d2.get_distance(t7program, road)
    t8dist = d2.get_distance(t8program, road)

    print("Total Distances Toy Examples")
    print(f"{t5program}: {t5dist}")
    print(f"{t6program}: {t6dist}")
    print(f"{t7program}: {t7dist}")
    print(f"{t8program}: {t8dist}")
    print("\n\n")

    p2_path = d2.parse_input(f1)
    p2_program = d2.get_max_program(p2_path)
    p2_dist = d2.get_distance(p2_program, road)
    print(f"Total Distance: {p2_dist}\n\n")