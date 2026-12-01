from ccc_levels.abstract_level import AbstractLevel
from ccc_pathfinding.sq_bfs import GridBFS, Cell, Location
from ccc_pathfinding.cell_tags import CellTags
import heapq

class Level5(AbstractLevel):
    
    # ----- constructor: -----
    
    def __init__(self) -> None:
        super().__init__(5)
        
    # ----- methods: -----
    
    def solve_singular(self, file: str) -> None:
        input = self.file_access.read_file(file)
        out = []

        line = 0

        size = int(input[line])
        grid_list = list()

        bfs_grid = GridBFS(size)
        
        for _ in range(size):
            line += 1
            grid_list.append(input[line])
        bfs_grid.parseFromList(grid_list)

        line += 1

        pacman_coords = input[line].split(' ')
        pacman_loc: Location = (int(pacman_coords[0])-1, int(pacman_coords[1])-1)
            
        #coin_count = 0

        line += 1
        ghost_count = int(input[line])

        ghost_dict = {}
        
        for i in range(ghost_count):
            line += 1
            ghost_coords = input[line].split(' ')
            ghost_loc: Location = (int(ghost_coords[0])-1, int(ghost_coords[1])-1)

            line += 1
            ghost_seq_len = int(input[line]) * 2

            line += 1
            ghost_seq = input[line] + input[line][::-1]

            ghost_dict[i] = Ghost(ghost_loc, ghost_seq, ghost_seq_len)

        # No idea anymore so I am trying out Dijkstra's for studying.

        pq = []

        dist = {}
        prev = {}
        coin_loc = (0, 0)

        for y in range(size):
            for x in range(size):
                dist[(y, x)] = float('inf')
                prev[(y, x)] = None

        dist[pacman_loc] = 0
        prev[pacman_loc] = pacman_loc
        heapq.heappush(pq, (0, pacman_loc))

        while pq:
            print(pq)
            d, u = heapq.heappop(pq)

            for v in bfs_grid.neighbors(u):
                weight = 1

                viable = True
                for ghost in ghost_dict.values():
                    (g_row, g_col) = ghost.location
                    index = int(d)
                    seq_c = ghost.sequence[:index]
                    g_row -= (seq_c.count('U'))
                    g_row += (seq_c.count('D'))
                    g_col -= (seq_c.count('L'))
                    g_col += (seq_c.count('R'))

                    if (g_row, g_col) == v:
                        viable = False
                        break
                    
                if not viable:
                    continue

                if bfs_grid.get_cell(v).tag == CellTags.COIN:
                    coin_loc = v
                    prev[v] = u
                    break
                
                if dist[v] > d + weight:
                    dist[v] = d + weight
                    prev[v] = u
                    heapq.heappush(pq, (dist[v], v))
        #raise Exception('Coin not found.')


        pac_commands = construct_commands(prev, coin_loc, pacman_loc)

        out.append(pac_commands)
        
        self.file_access.save_file(file, out)
        return None

class Ghost:
    def __init__(self, location, sequence, sequence_len):
        self.location: Location = location
        self.sequence: str = sequence
        self.sequence_len: int = sequence_len

def construct_commands(path: dict[Location, Location], coin_loc: Location, pac_loc: Location) -> str:
    current = coin_loc
    (cur_row, cur_col) = current
    (bef_row, bef_col) = path[current]
    (pac_row, pac_col) = pac_loc
    commands = ''

    while True:
        if cur_row != bef_row:
            if cur_row < bef_row:
                commands += 'U'
            else:
                commands += 'D'
        elif cur_col != bef_col:
            if cur_col < bef_col:
                commands += 'L'
            else:
                commands += 'R'
        else:
            print("Help...")
            return "Hello World"

        current = path[current]
        (cur_row, cur_col) = current
        (bef_row, bef_col) = path[current]

        if cur_row == pac_row and cur_col == pac_col:
            break

    return commands[::-1]
