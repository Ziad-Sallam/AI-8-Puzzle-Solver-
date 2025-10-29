import tkinter as tk
from tkinter import ttk
import random, time
from board import Board
import heapq

# 8-Puzzle constants
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def is_solvable(state):
    inv_count = sum(
        1 for i in range(8) for j in range(i + 1, 9)
        if state[i] and state[j] and state[i] > state[j]
    )
    return inv_count % 2 == 0




 # ToDO: implement every algorithm
 # the states are represented as tuples of 9 integers, where 0 represents the empty tile.
 # example: (1, 2, 3, 4, 5, 6, 7, 8, 0)
 # maps to :[
 #             [1, 2, 3],
 #             [4, 5, 6],
 #             [7, 8, 0]
 #             ]
def solve_dfs(start):
    initial_board = Board(start)
    frontier = [initial_board]
    explored_nodes = set()
    max_depth = 0
    while frontier:
        board = frontier.pop()
        explored_nodes.add(tuple(board.state.flatten())) 
        if board.goal_test():
            path = []
            while board:
                path.append(tuple(board.state.flatten()))
                board = board.parent
            path.reverse()
            return path  
        for neighbor in board.neighbors()[::-1]:
            if tuple(neighbor.state.flatten()) not in explored_nodes:
                frontier.append(neighbor)
                explored_nodes.add(tuple(neighbor.state.flatten()))
                max_depth = max(max_depth, neighbor.depth)
    return None
def a_star(start, heur):
    initial_board = Board(start)
    frontier = []
    heapq.heappush(frontier, initial_board)
    explored_nodes = set()
    max_depth = 0

    while frontier:
        board = heapq.heappop(frontier)

        if tuple(board.state.flatten()) in explored_nodes:
            continue
        explored_nodes.add(tuple(board.state.flatten()))

        if board.goal_test():
            path = []
            while board:
                path.append(tuple(board.state.flatten()))
                board = board.parent
            path.reverse()
            print(f"Max Depth: {max_depth}, Explored: {len(explored_nodes)}")
            return path

        for neighbor in board.neighbors():
            if tuple(neighbor.state.flatten()) not in explored_nodes:
                heapq.heappush(frontier, neighbor)
                max_depth = max(max_depth, neighbor.depth)

    return None
def solve_bfs(start):
    initial_board = Board(start)
    frontier = [initial_board]
    explored_nodes = set()
    max_depth = 0
    while frontier:
        board = frontier.pop(0)
        explored_nodes.add(tuple(board.state.flatten())) 
        if board.goal_test():
            path = []
            while board:
                path.append(tuple(board.state.flatten()))
                board = board.parent
            path.reverse()
            return path  
        for neighbor in board.neighbors()[::-1]:
            if tuple(neighbor.state.flatten()) not in explored_nodes:
                frontier.append(neighbor)
                explored_nodes.add(tuple(neighbor.state.flatten()))
                max_depth = max(max_depth, neighbor.depth)
    return None
def solve_iddfs(start): 
    initial_board = Board(start)
    def dls(board, limit, explored):
        if board.goal_test():
            path = []
            while board:
                path.append(tuple(board.state.flatten()))
                board = board.parent
            path.reverse()
            return path  
        elif limit <= 0:
            return None
        explored.add(tuple(board.state.flatten()))
        for neighbor in board.neighbors():
            if tuple(neighbor.state.flatten()) not in explored:
                result = dls(neighbor, limit - 1, explored)
                if result is not None:
                    return result
        return None
    for depth in range(50):
        explored_nodes = set()
        result = dls(initial_board, depth, explored_nodes)
        if result is not None:
            return result
    return None

# ----- GUI -----
class EightPuzzleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("8-Puzzle Solver v3")
        self.state = list(GOAL)
        self.solution_path, self.solution_index = None, 0

        self.setup_style()
        self.create_widgets()
        self.update_ui()
        self.heur=0

    def setup_style(self):
        self.heur=0
        self.bg_color = "#222831"
        self.tile_color = "#00ADB5"
        self.empty_color = "#393E46"
        self.text_color = "#EEEEEE"
        self.accent_color = "#08D9D6"

        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TButton', font=('Segoe UI', 12, 'bold'), padding=6, relief='flat')
        style.configure('TLabel', background=self.bg_color, foreground=self.text_color, font=('Segoe UI', 11))

        self.root.configure(bg=self.bg_color)

    def create_widgets(self):
        title = ttk.Label(self.root, text="8-Puzzle Solver", font=('Segoe UI', 20, 'bold'))
        title.pack(pady=10)

        self.grid_frame = ttk.Frame(self.root)
        self.grid_frame.pack(pady=10)

        self.tiles = []
        for i in range(9):
            btn = tk.Button(self.grid_frame, text='', font=('Segoe UI', 18, 'bold'), width=4, height=2,
                            bg=self.tile_color, fg=self.text_color, relief='flat', command=lambda i=i: self.click_tile(i))
            btn.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.tiles.append(btn)

        self.status_frame = ttk.Frame(self.root)
        self.status_frame.pack(pady=5)

        self.status_label = ttk.Label(self.status_frame, text="Message: Ready")
        self.status_label.grid(row=0, column=0, padx=10)

        self.info_label = ttk.Label(self.status_frame, text="Moves: 0 | Heuristic: 0 | Solvable: Yes")
        self.info_label.grid(row=1, column=0, padx=10)

        control_frame = ttk.Frame(self.root)
        control_frame.pack(pady=15)

        self.alg_var = tk.StringVar(value="A* (Manhattan)")
        ttk.Label(control_frame, text="Algorithm:").grid(row=0, column=0, padx=5)
        ttk.OptionMenu(control_frame, self.alg_var,self.alg_var.get(), "A* (Manhattan)", "A* (Euclidean)", "BFS", "DFS", "Iterative DFS").grid(row=0, column=1, padx=5)

        ttk.Button(control_frame, text="Shuffle", command=self.shuffle).grid(row=0, column=2, padx=5)
        ttk.Button(control_frame, text="Set State", command=self.set_state).grid(row=0, column=3, padx=5)
        ttk.Button(control_frame, text="Solve", command=self.solve).grid(row=0, column=4, padx=5)
        ttk.Button(control_frame, text="◀ Prev", command=self.prev_step).grid(row=0, column=5, padx=5)
        ttk.Button(control_frame, text="Next ▶", command=self.next_step).grid(row=0, column=6, padx=5)
        ttk.Button(control_frame, text="Reset", command=self.reset).grid(row=0, column=7, padx=5)
        ttk.Button(control_frame, text="Quit", command=self.root.quit).grid(row=0, column=8, padx=5)

    def update_ui(self):
        for i, val in enumerate(self.state):
            tile = self.tiles[i]
            if val == 0:
                tile.config(text='', bg=self.empty_color)
            else:
                tile.config(text=str(val), bg=self.tile_color)
        solv = is_solvable(self.state)
        self.info_label.config(text=f"Moves: {self.solution_index} | Heuristic: {Board(self.state).heur(self.heur)} | Solvable: {'Yes' if solv else 'No'}"
)


    def show_message(self, msg):
        self.status_label.config(text=f"Message: {msg}")

    def click_tile(self, i):
        zero = self.state.index(0)
        if abs(zero // 3 - i // 3) + abs(zero % 3 - i % 3) == 1:
            self.state[zero], self.state[i] = self.state[i], self.state[zero]
            self.update_ui()

    def shuffle(self):
        while True:
            random.shuffle(self.state)
            if is_solvable(self.state):
                break
        self.solution_path = None
        self.solution_index = 0
        self.show_message("Shuffled!")
        self.update_ui()

    def set_state(self):
        win = tk.Toplevel(self.root)
        win.title("Set Initial State")
        ttk.Label(win, text="Enter 9 numbers (0-8) separated by spaces:").pack(padx=10, pady=5)
        entry = ttk.Entry(win, width=30)
        entry.pack(pady=5)

        def apply():
            try:
                nums = list(map(int, entry.get().split()))
                if len(nums) != 9 or sorted(nums) != list(range(9)):
                    raise ValueError
                if not is_solvable(nums):
                    self.show_message("Entered state is unsolvable.")
                else:
                    self.state = nums
                    self.show_message("State updated.")
                    self.update_ui()
                win.destroy()
            except ValueError:
                self.show_message("Invalid input.")
                win.destroy()

        ttk.Button(win, text="Apply", command=apply).pack(pady=5)

    def reset(self):
        self.state = list(GOAL)
        self.solution_path = None
        self.solution_index = 0
        self.show_message("Reset to goal state.")
        self.update_ui()

    def solve(self):
        start = tuple(self.state)
        alg = self.alg_var.get()
        self.show_message(f"Solving using {alg}...")
        if start == GOAL:
            self.show_message("Already solved!")
            return
        if not is_solvable(start):
            self.show_message("Unsolvable configuration.")
            return

        start_time = time.time()
        if alg == "A* (Manhattan)":
            path = a_star(start,0)
        
        elif alg == "A* (Euclidean)":
            self.heur=1
            path =a_star(start, 1)
            
        elif alg == "BFS":
            path = solve_bfs(start)
        elif alg == "DFS":
            path = solve_dfs(start)
        elif alg == "Iterative DFS":
            path = solve_iddfs(start)
        else:
            self.show_message("Unknown algorithm.")
            return

        if not path:
            self.show_message("No solution found.")
            return

        elapsed = time.time() - start_time
        self.solution_path, self.solution_index = path, 0
        print("--------------------------------------------------------------")
        print(self.solution_path)
        print("--------------------------------------------------------------")

        self.show_message(f"Solved in {len(path)-1} moves ({elapsed:.3f}s) using {alg}.")
        self.update_ui()

    def next_step(self):
        if not self.solution_path: return
        if self.solution_index < len(self.solution_path) - 1:
            self.solution_index += 1
            self.state = list(self.solution_path[self.solution_index])
            self.update_ui()

    def prev_step(self):
        if not self.solution_path: return
        if self.solution_index > 0:
            self.solution_index -= 1
            self.state = list(self.solution_path[self.solution_index])
            self.update_ui()

if __name__ == "__main__":
    root = tk.Tk()
    app = EightPuzzleGUI(root)
    root.mainloop()
