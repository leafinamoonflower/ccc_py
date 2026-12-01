from ccc_pathfinding.cell_tags import CellTags
from queue import Queue


class GridBFS:
    
    # ----- constructor: -----
    
    def __init__(self, rows):
        self.grid: list = list()
        for i in range(rows):
            self.grid.append(list())
    
    # ----- methods: -----
    
    def parseFromList(self, lists: list):
        self.grid = list()
        for row in range(len(lists)):
            line = lists[row]
            row_list = list()
            if type(line) is str:
                line = list(line)
            for col in range(len(line)):
                character = line[col]
                if character == 'E' or character == 'P':
                    row_list.append(Cell(Location(row, col), CellTags.PASSABLE))
                elif character == 'W':
                    row_list.append(Cell(Location(row, col), CellTags.IMPASSABLE))
                elif character == 'C':
                    row_list.append(Cell(Location(row, col), CellTags.COIN))
                else:
                    print('couldn\'t parse cell (O/X), creating empty')
                    row_list.append(Cell(Location(row, col), CellTags.PASSABLE))
            self.grid.append(row_list)
                
    def print_grid(self):
        out = '['
        for row in self.grid:
            row_out = '['
            for cell in row:
                if cell.tag == CellTags.PASSABLE:
                    row_out += '_, '
                else:
                    row_out += 'X, '
            row_out = row_out[:-2] + ']\n '
            out += row_out
        out = out[:-2] + ']'
        print(out)

    def bfs(self, start: Location, end: Location):
        queue = Queue[Location]()
        queue.put(start)

        visited_from: dict[Location, Location] = {}
        visited_from[start] = start

        while not queue.empty():
            current: Location = queue.get()

            if current == end:
                break

            for next in self.neighbors(current):
                if next not in visited_from:
                    queue.put(next)
                    visited_from[next] = current

        return visited_from

    def in_bounds(self, location) -> bool:
        row = location.row
        col = location.col
        return 0 <= row < len(self.grid) and 0 <= col < len(self.grid[0])

    def passable(self, location) -> bool:
        row = location.row
        col = location.col
        return False if self.grid[row][col].tag == CellTags.IMPASSABLE else True
        
    def neighbors(self, location):
        row = location.row
        col = location.col
        neighbors = [Location(row, col+1), Location(row, col-1), Location(row+1, col), Location(row-1, col)]
        results = filter(self.in_bounds, neighbors)
        results = filter(self.passable, results)
        return list(results)

    def get_cell(self, location) -> Cell:
        return self.grid[location.row][location.col]
            
class Cell:
    def __init__(self, location, tag: CellTags = CellTags.PASSABLE):
        self.location: Location = location
        self.tag: CellTags = tag

class Location:
    def __init__(self, row, col):
        self.row: int = row
        self.col: int = col
