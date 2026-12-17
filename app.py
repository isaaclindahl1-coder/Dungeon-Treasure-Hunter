class Space:
    
    def __init__(self):
        self.is_wall = False
        self.objects = []
    
    def get_symbol(self):
        if self.is_wall == True:
            return "#"
        else:
            return "."
            
        

        
class Dungeon(Space): # Width = 10 | Height =  10
    def __init__(self, width, height):
        super().__init__()
        self.width = width
        self.height = height
        self.grid = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                space = Space()
                if x == 0 or x == self.width - 1 or y == 0 or y == self.height - 1:
                    space.is_wall = True
                row.append(space)
            self.grid.append(row)
               

    def is_valid_position(self,x, y):
        if x >= 0 and x < self.width and y >= 0 and y < self.height:
            return True
        return False
        
        
        

    def get_space(self, x, y):
        if self.is_valid_position(x, y):
            return self.grid[y][x]
        return False
        

    def set_wall(self,x,y):
        space = self.get_space(x, y)
        space.is_wall = True
        
        pass

    def display(self):
        for row in self.grid:
            symbols = []
            for space in row:
                symbol = space.get_symbol()
                symbols.append(symbol)
            print(" ".join(symbols))


def main():
    dungeon = Dungeon(width=10, height=10)
    space = dungeon.get_space(2, 3)
    
    space = Space()
    space.is_wall = False
    
    space = dungeon.get_space(2, 3)
    dungeon.set_wall(2, 2)
    dungeon.set_wall(3, 2)
    dungeon.set_wall(5, 3)
    dungeon.set_wall(5, 4)
    dungeon.set_wall(3, 6)
    dungeon.set_wall(4, 6)

    dungeon.display()
    
    
    

if __name__ == "__main__":
    main()