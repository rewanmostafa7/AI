import tkinter as tk
from tkinter import messagebox
import random
from collections import deque
import time

# إعدادات الألوان (نفس الروح اللي طلبتيها)
BG_COLOR = "#2C2C2C"
WALL_COLOR = "#000000"
PATH_COLOR = "#979696"
PLAYER_COLOR = "#7369FF"
GOAL_COLOR = "#4CAF50"
SOLVE_COLOR = "#FFD700"

CELL_SIZE = 30
GRID_SIZE = 15 # حجم المتاهة 15x15

class AI_MazeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Maze AI Solver - BFS Mode")
        self.root.configure(bg=BG_COLOR)
        
        self.grid = []
        self.player_pos = [1, 1]
        self.goal_pos = [GRID_SIZE-2, GRID_SIZE-2]
        
        self.canvas = tk.Canvas(root, width=GRID_SIZE*CELL_SIZE, height=GRID_SIZE*CELL_SIZE, 
                               bg=WALL_COLOR, highlightthickness=0)
        self.canvas.pack(pady=20, padx=20)
        
        self.generate_maze()
        self.draw_maze()
        
        # الأزرار
        btn_frame = tk.Frame(root, bg=BG_COLOR)
        btn_frame.pack(pady=10)
        
        self.solve_btn = tk.Button(btn_frame, text="AI Solve (BFS)", font=("Arial", 12, "bold"),
                                  bg=GOAL_COLOR, fg="white", command=self.ai_solve)
        self.solve_btn.pack(side=tk.LEFT, padx=10)
        
        self.reset_btn = tk.Button(btn_frame, text="New Maze", font=("Arial", 12, "bold"),
                                  bg=PLAYER_COLOR, fg="white", command=self.reset_game)
        self.reset_btn.pack(side=tk.LEFT, padx=10)

        # ربط الكيبورد للحركة اليدوية
        self.root.bind("<KeyPress>", self.move_player)

    def generate_maze(self):
        # مصفوفة مليانة حوائط (1 يعني حيطة، 0 يعني طريق)
        self.grid = [[1 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        
        def walk(r, c):
            self.grid[r][c] = 0
            dirs = [(0, 2), (0, -2), (2, 0), (-2, 0)]
            random.shuffle(dirs)
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 < nr < GRID_SIZE-1 and 0 < nc < GRID_SIZE-1 and self.grid[nr][nc] == 1:
                    self.grid[r + dr//2][c + dc//2] = 0
                    walk(nr, nc)

        walk(1, 1)
        self.grid[self.goal_pos[0]][self.goal_pos[1]] = 0

    def draw_maze(self):
        self.canvas.delete("all")
        for r in range(GRID_SIZE):
            for c in range(GRID_SIZE):
                x1, y1 = c * CELL_SIZE, r * CELL_SIZE
                x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE
                
                if self.grid[r][c] == 1:
                    color = WALL_COLOR
                else:
                    color = PATH_COLOR
                
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#333")

        # رسم اللاعب والهدف
        self.player_rect = self.draw_cell(self.player_pos[0], self.player_pos[1], PLAYER_COLOR)
        self.draw_cell(self.goal_pos[0], self.goal_pos[1], GOAL_COLOR)

    def draw_cell(self, r, c, color):
        x1, y1 = c * CELL_SIZE, r * CELL_SIZE
        x2, y2 = x1 + CELL_SIZE, y1 + CELL_SIZE
        return self.canvas.create_rectangle(x1+3, y1+3, x2-3, y2-3, fill=color, outline="")

    def move_player(self, event):
        r, c = self.player_pos
        if event.keysym == 'Up' and self.grid[r-1][c] == 0: r -= 1
        elif event.keysym == 'Down' and self.grid[r+1][c] == 0: r += 1
        elif event.keysym == 'Left' and self.grid[r][c-1] == 0: c -= 1
        elif event.keysym == 'Right' and self.grid[r][c+1] == 0: c += 1
        
        self.player_pos = [r, c]
        self.canvas.coords(self.player_rect, c*CELL_SIZE+3, r*CELL_SIZE+3, (c+1)*CELL_SIZE-3, (r+1)*CELL_SIZE-3)
        
        if self.player_pos == self.goal_pos:
            messagebox.showinfo("Winner", "You reached the goal!")

    def ai_solve(self):
        start = tuple(self.player_pos)
        goal = tuple(self.goal_pos)
        
        queue = deque([(start, [])])
        visited = {start}
        
        while queue:
            (r, c), path = queue.popleft()
            
            if (r, c) == goal:
                self.animate_solution(path)
                return

            for dr, dc in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < GRID_SIZE and 0 <= nc < GRID_SIZE and self.grid[nr][nc] == 0:
                    if (nr, nc) not in visited:
                        visited.add((nr, nc))
                        queue.append(((nr, nc), path + [(nr, nc)]))

    def animate_solution(self, path):
        for r, c in path:
            if [r, c] != self.goal_pos:
                self.draw_cell(r, c, SOLVE_COLOR)
                self.root.update()
                time.sleep(0.05)
        messagebox.showinfo("AI Done", "Maze Solved by BFS!")

    def reset_game(self):
        self.player_pos = [1, 1]
        self.generate_maze()
        self.draw_maze()

if __name__ == "__main__":
    root = tk.Tk()
    game = AI_MazeGame(root)
    root.mainloop()