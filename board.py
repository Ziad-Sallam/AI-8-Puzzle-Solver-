import numpy as np

class Board:
    parent = None
    state = None
    operator = None
    depth = 0
    zero = None
    cost = 0

    def __init__(self, state, parent=None, operator=None, depth=0, heurr=0):
        self.state = np.array(state)
        self.parent = parent
        self.operator = operator
        self.depth = depth
        self.zero = self.find_0()
        self.cost = self.depth + self.heur(heurr)

    def __lt__(self, other):
        if self.cost != other.cost:
            return self.cost < other.cost
        else:
            operator_priority={'Up': 0, 'Down': 1, 'Left': 2, 'Right': 3}
            return operator_priority[self.operator] < operator_priority[other.operator]
    
    def __str__(self):
        return str(self.state[:3]) + '\n' \
            + str(self.state[3:6]) + '\n' \
            + str(self.state[6:]) + ' ' + str(self.depth) + str(self.operator) + '\n'
    
    def goal_test(self):
        if np.array_equal(self.state, np.arange(9)): 
            return True
        else:
            return False
        
    def manhattan(self):
        state = self.index(self.state)
        distance = 0
        for tile in range(1, 9): 
            distance += abs(state[tile] // 3 - tile // 3) + abs(state[tile] % 3 - tile % 3)
        return distance

    
    def euclidean(self):
        state=self.index(self.state)
        distance = 0
        for tile in range(1, 9):
            distance += ((state[tile] // 3 - tile // 3) ** 2 +
                        (state[tile] % 3 - tile % 3) ** 2) ** 0.5
    
        return distance


    def heur(self,i):
        if i == 0:
            return self.manhattan()
        return self.euclidean()

    def find_0(self):
        for i in range(9):
                if self.state[i] == 0:
                    return i
                
    def swap(self, i, j):
        new_state = np.array(self.state)
        new_state[i], new_state[j] = new_state[j], new_state[i]
        return new_state
                
    @staticmethod
    def index(state):
        index = np.array(range(9))
        for x, y in enumerate(state):
            index[y] = x
        return index
    def up(self):
        if self.zero > 2:
            return Board(self.swap(self.zero, self.zero - 3), self, 'Up', self.depth + 1)
        else:
            return None

    def down(self):
        if self.zero < 6:
            return Board(self.swap(self.zero, self.zero + 3), self, 'Down', self.depth + 1)
        else:
            return None

    def left(self):
        if self.zero % 3 != 0:
            return Board(self.swap(self.zero, self.zero - 1), self, 'Left', self.depth + 1)
        else:
            return None

    def right(self):
        if (self.zero + 1) % 3 != 0:
            return Board(self.swap(self.zero, self.zero + 1), self, 'Right', self.depth + 1)
        else:
            return None
    def neighbors(self):
        neighbors = [self.up(), self.down(), self.left(), self.right()]
        return list(filter(None, neighbors))



