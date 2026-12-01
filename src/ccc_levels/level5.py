from ccc_levels.abstract_level import AbstractLevel
from ccc_pathfinding.sq_bfs import GridBFS, Cell, Location
from ccc_pathfinding.cell_tags import CellTags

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
            
        line += 1
        max_seq_len = int(input[line])

        #coin_count = 0
        pac_commands = ''

        while bfs_grid.exist_coin():
            path, coin_loc = bfs_grid.bfs_coin(pacman_loc)
            bfs_grid.get_cell(coin_loc).tag = CellTags.PASSABLE
            pac_commands += construct_commands(path, coin_loc, pacman_loc)
            print(pac_commands)
            pacman_loc = coin_loc

        #line += 1
        #ghost_count = int(input[line])

        #ghost_dict = {}
        
        #for i in range(ghost_count):
        #    line += 1
        #    ghost_coords = input[line].split(' ')
        #    ghost_loc: Location = Location(int(ghost_coords[0])-1, int(ghost_coords[1])-1)

        #    line += 1
        #    ghost_seq_len = int(input[line])

        #    line += 1
        #    ghost_seq = input[line]

        #    ghost_dict[i] = Ghost(ghost_loc, ghost_seq, ghost_seq_len)

        # survived = True

        out.append(pac_commands)
        print(pac_commands)
        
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

        current = path[current]
        (cur_row, cur_col) = current
        (bef_row, bef_col) = path[current]

        if cur_row == pac_row and cur_col == pac_col:
            break

    return commands[::-1]
