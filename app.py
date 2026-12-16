class Space:
    
    def __init__(self):
        self.is_wall = False
        self.objects = []
    
    def get_symbol(self):
        if self.is_wall == True:
            return #
        else:
            return
            
        

        
class Dungeon(Space): # Width = 10 | Height =  10
    def __init__(self, width, height, ):
       super().__init__()
       self.width = width
       self.height = height
       self.grid = [self.objects]

    def is_valid_position(x, y):
        pass
        

    def get_space(x,y):
        pass

    def set_wall(x,y):
        is_wall = True
        pass

    def display():
        pass


def main():
    print(grid)

if __name__ == "__main__":
    main()