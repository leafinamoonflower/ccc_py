from ccc_pathfinding.cell_tags import CellTags
from queue import Queue

Location = tuple[int, int]

class Cell:
    def __init__(self, location, tag: CellTags = CellTags.PASSABLE):
        self.location: Location = location
        self.tag: CellTags = tag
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
                if character == 'E' or character == 'P' or character == 'G':
                    row_list.append(Cell((row, col), CellTags.PASSABLE))
                elif character == 'W':
                    row_list.append(Cell((row, col), CellTags.IMPASSABLE))
                elif character == 'C':
                    row_list.append(Cell((row, col), CellTags.COIN))
                else:
                    print('couldn\'t parse cell (O/X), creating empty')
                    row_list.append(Cell((row, col), CellTags.PASSABLE))
            self.grid.append(row_list)
                
    def print_grid(self):
        out = '['
        for row in self.grid:
            row_out = '['
            for cell in row:
                if cell.tag == CellTags.PASSABLE:
                    row_out += '_, '
                elif cell.tag == CellTags.COIN:
                    row_out += 'c, '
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

    def bfs_coin(self, start: Location):
        queue = Queue[Location]()
        queue.put(start)

        visited_from: dict[Location, Location] = {}
        visited_from[start] = start

        while not queue.empty():
            current: Location = queue.get()

            if self.get_cell(current).tag == CellTags.COIN:
                break

            for next in self.neighbors(current):
                if next not in visited_from:
                    queue.put(next)
                    visited_from[next] = current

        #self.print_grid()
        return visited_from, current

    def in_bounds(self, location: Location) -> bool:
        (row, col) = location
        return 0 <= row < len(self.grid) and 0 <= col < len(self.grid[0])

    def passable(self, location) -> bool:
        (row, col) = location
        return False if self.grid[row][col].tag == CellTags.IMPASSABLE else True
        
    def neighbors(self, location):
        (row, col) = location
        neighbors = [(row, col+1), (row, col-1), (row+1, col), (row-1, col)]
        results = filter(self.in_bounds, neighbors)
        results = filter(self.passable, results)
        return list(results)

    def get_cell(self, location) -> Cell:
        (row, col) = location
        return self.grid[row][col]

    def exist_coin(self) -> bool:
        for row in self.grid:
            for cell in row:
                if cell.tag == CellTags.COIN:
                    return True
        return False
            
