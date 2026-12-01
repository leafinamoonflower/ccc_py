from ccc_levels.abstract_level import AbstractLevel
from ccc_pathfinding.sq_bfs import GridBFS, Cell, Location
from ccc_pathfinding.cell_tags import CellTags

class Level2(AbstractLevel):
    
    # ----- constructor: -----
    
    def __init__(self) -> None:
        super().__init__(2)
        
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
        pacman_loc: Location = Location(int(pacman_coords[0])-1, int(pacman_coords[1])-1)
            
        line += 1
        sequence_len = int(input[line])

        coin_count = 0

        line += 1
        commands = input[line]
        for i in range(sequence_len):
            ch = commands[i]
            if ch == 'L':
                pacman_loc.col -= 1
            elif ch == 'R':
                pacman_loc.col += 1
            elif ch == 'U':
                pacman_loc.row -= 1
            elif ch == 'D':
                pacman_loc.row += 1
            else:
                raise IndexError("Command index out of bounds!")

            if bfs_grid.get_cell(pacman_loc).tag == CellTags.COIN:
                coin_count += 1
                bfs_grid.get_cell(pacman_loc).tag = CellTags.PASSABLE
        

        out.append(str(coin_count))
        print(coin_count)
        
        self.file_access.save_file(file, out)
        return None
