from collections import defaultdict

class D6:
    def parse_input(self, fname):
        try:
            light_net = defaultdict(set)
            with open(fname, 'r') as file:
                lines = file.readlines()
                for line in lines:
                    light_id, lights = line.strip().split('-')
                    connections = lights.split(',')
                    for cx in connections:
                        if cx:
                            light_net[int(light_id)].add(int(cx))
                            light_net[int(cx)].add(int(light_id))

        except FileNotFoundError:
            print(f"File {fname} not found.")
            raise
        except ValueError:
            print(f"Error processing the file {fname}.")
            raise

        return light_net

    def find_center(self, network) -> int:
        ecc = {}
        for start in list(network):
            seen, frontier, steps = {start}, {start}, 0
            while frontier:
                frontier = {n for u in frontier for n in network.get(u, ()) if n not in seen}
                if frontier:
                    seen |= frontier
                    steps += 1
            ecc[start] = steps if len(seen) == len(network) else float("inf")
        radius = min(ecc.values())
        return [] if radius == float("inf") else [u for u, d in ecc.items() if d == radius]

if __name__ == "__main__":
    d6 = D6()

    print("Part 1")

    tfile = 'input/toyin.txt'
    tnet = d6.parse_input(tfile)
    ctr_tnet = d6.find_center(tnet)
    print(f"Center of {tfile}: {ctr_tnet}")

    p1file = 'input/p1.txt'
    p1net = d6.parse_input(p1file)
    ctr_p1 = d6.find_center(p1net)
    print(f"Center of {p1file}: {ctr_p1}")