from ccc_levels.abstract_level import AbstractLevel

class Level1(AbstractLevel):
    
    # ----- constructor: -----
    
    def __init__(self) -> None:
        super().__init__(1)
        
    # ----- methods: -----
    
    def solve_singular(self, file: str) -> None:
        input = self.file_access.read_file(file)
        out = []

        line = 0

        size = int(input[line])
        coin_count = 0
        
        for i in range(size):
            line += 1
            coin_count += input[line].count('C')

        out.append(str(coin_count))
        print(str(coin_count))
        
        self.file_access.save_file(file, out)
        return None
