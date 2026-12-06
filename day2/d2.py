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
        # indexed_stations = list(enumerate(path))
        # found = []
        # start_pos = 0

        # Travel to each station. Return index of last station.
        # for c in program:
        #     # Start from index of previous station + 1
        #     for index, s in indexed_stations[start_pos:]:
        #         # TODO: Check if this looks for next letter in stations. Cannot repeat current starting index.
        #         if s == c and index != 0:
        #             found.append((index, s))
        #             start_pos = index + 1   # Moves starting pointer past the found item
        #             break

        # print(found)

        # return found[-1][0]

        curr_pos = 0 # always starts from 'r
        total_dist = 0
        n = len(path)

        for c in program:
            target = road.index(c)
            total_dist += (target - curr_pos - 1) % n + 1
            curr_pos = target

        return total_dist

if __name__ == "__main__":

    # Part 1

    d2 = D2()
    road = "roygbv"
    # ftoy = 'input/toy.txt'
    t1 = list('obbvb')
    t2 = list('roygbv')
    t3 = list('vbgyor')
    t4 = list('vvvvvv')
    print(f"PROGRAMS\n{t1}\n{t2}\n{t3}\n{t4}\n\n")

    t1dist = d2.get_distance(t1, road)
    t2dist = d2.get_distance(t2, road)
    t3dist = d2.get_distance(t3, road)
    t4dist = d2.get_distance(t4, road)

    print("Total Distances Toy Examples")
    print(t1dist)
    print(t2dist)
    print(t3dist)
    print(t4dist)
    print("\n\n")

    # path = d2.parse_input(ftoy)
    # print(path)
    # start = d2.get_start('r', path)
    # print(start)
    # adjust_path = d2.adjust_stations(start, path)
    # print(adjust_path)

    # t1dist = d2.get_distance(t1, adjust_path)
    # t2dist = d2.get_distance(t2, adjust_path)
    # t3dist = d2.get_distance(t3, adjust_path)
    # t4dist = d2.get_distance(t4, adjust_path)

    # print(t1dist)
    # print(t2dist)
    # print(t3dist)
    # print(t4dist)


    f1 = 'input/p1.txt'
    p1_path = d2.parse_input(f1)
    # p1_start = d2.get_start('r', p1_path)
    # print(p1_start)
    # p1_adj_path = d2.adjust_stations(p1_start, p1_path)
    # print(p1_adj_path)

    p1dist = d2.get_distance(p1_path, road)
    print(f"Total Distance Part 1\n{p1dist}\n")
