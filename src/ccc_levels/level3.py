from ccc_levels.abstract_level import AbstractLevel
from ccc_pathfinding.sq_bfs import GridBFS, Cell, Location
from ccc_pathfinding.cell_tags import CellTags

class Level3(AbstractLevel):
    
    # ----- constructor: -----
    
    def __init__(self) -> None:
        super().__init__(3)
        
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
        pac_sequence_len = int(input[line])

        coin_count = 0

        line += 1
        pac_commands = input[line]

        line += 1
        ghost_count = int(input[line])

        ghost_dict = {}
        
        for i in range(ghost_count):
            line += 1
            ghost_coords = input[line].split(' ')
            ghost_loc: Location = Location(int(ghost_coords[0])-1, int(ghost_coords[1])-1)

            line += 1
            ghost_seq_len = int(input[line])

            line += 1
            ghost_seq = input[line]

            ghost_dict[i] = Ghost(ghost_loc, ghost_seq, ghost_seq_len)

        survived = True
        
        for i in range(pac_sequence_len):
            for ghost in ghost_dict.values():
                ch = ghost.sequence[i]
                if ch == 'L':
                    ghost.location.col -= 1
                elif ch == 'R':
                    ghost.location.col += 1
                elif ch == 'U':
                    ghost.location.row -= 1
                elif ch == 'D':
                    ghost.location.row += 1
                else:
                    raise IndexError("Command index out of bounds!")
            
            ch = pac_commands[i]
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


            for ghost in ghost_dict.values():
                if ghost.location.row == pacman_loc.row and ghost.location.col == pacman_loc.col:
                    survived = False
                    break
            if not survived:
                break

            if bfs_grid.get_cell(pacman_loc).tag == CellTags.IMPASSABLE:
                survived = False
                break
            elif bfs_grid.get_cell(pacman_loc).tag == CellTags.COIN:
                coin_count += 1
                bfs_grid.get_cell(pacman_loc).tag = CellTags.PASSABLE
        
        out_str = str(coin_count) + ' '
        if survived:
            out_str += "YES"
        else:
            out_str += "NO"
        out.append(out_str)
        print(out_str)
        
        self.file_access.save_file(file, out)
        return None

class Ghost:
    def __init__(self, location, sequence, sequence_len):
        self.location: Location = location
        self.sequence: str = sequence
        self.sequence_len: int = sequence_len
