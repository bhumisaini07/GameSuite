import tkinter as tk
import random

# --- Config ---
SIZE = 30        # grid cell size
WIDTH = 20       # number of cells wide
HEIGHT = 15      # number of cells tall
DELAY = 120      # speed (ms)

class SnakeGame:
    def __init__(self, root):
        self.root = root
        root.title("Simple Snake Game")

        # Canvas
        self.canvas = tk.Canvas(root, width=WIDTH*SIZE, height=HEIGHT*SIZE, bg="black")
        self.canvas.pack()

        # Bind keys
        root.bind("<Key>", self.key_handler)

        # Instruction screen
        self.show_instructions = True

        self.draw_instructions()

    def start_game(self):
        self.show_instructions = False
        self.reset()
        self.move()

    def draw_instructions(self):
        self.canvas.delete("all")
        msg = (
            "SNAKE GAME\n\n"
            "Instructions:\n"
            "→ Use Arrow Keys to Move\n"
            "→ Press P to Pause/Resume\n"
            "→ Press R to Restart\n\n"
            "Press S to Start the Game"
        )
        self.canvas.create_text(
            WIDTH*SIZE//2,
            HEIGHT*SIZE//2,
            text=msg,
            fill="white",
            font=("Arial", 18),
            justify="center"
        )

    def reset(self):
        self.direction = "Right"
        self.paused = False
        self.game_over = False

        # Snake initial position
        self.snake = [(5, 5), (6, 5), (7, 5)]
        self.food = self.new_food()

    def new_food(self):
        while True:
            f = (random.randint(0, WIDTH-1), random.randint(0, HEIGHT-1))
            if f not in self.snake:
                return f

    def key_handler(self, event):
        key = event.keysym.lower()

        if self.show_instructions:
            if key == "s":
                self.start_game()
            return

        # Movement
        if event.keysym in ("Up", "Down", "Left", "Right"):
            opposite = {"Up":"Down", "Down":"Up", "Left":"Right", "Right":"Left"}
            if opposite[event.keysym] != self.direction:
                self.direction = event.keysym

        # Pause
        elif key == "p":
            self.paused = not self.paused

        # Restart
        elif key == "r":
            self.reset()

    def move(self):
        if not self.paused and not self.game_over:
            self.update_snake()
            self.draw()

        if not self.show_instructions:
            self.root.after(DELAY, self.move)

    def update_snake(self):
        head_x, head_y = self.snake[-1]

        if self.direction == "Up":
            head_y -= 1
        elif self.direction == "Down":
            head_y += 1
        elif self.direction == "Left":
            head_x -= 1
        elif self.direction == "Right":
            head_x += 1

        new_head = (head_x, head_y)

        # Wall collision
        if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
            self.game_over = True
            return

        # Self collision
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.append(new_head)

        # Food
        if new_head == self.food:
            self.food = self.new_food()
        else:
            self.snake.pop(0)

    def draw(self):
        self.canvas.delete("all")

        # Food
        fx, fy = self.food
        self.canvas.create_rectangle(fx*SIZE, fy*SIZE, fx*SIZE+SIZE, fy*SIZE+SIZE, fill="red")

        # Snake
        for x, y in self.snake:
            self.canvas.create_rectangle(x*SIZE, y*SIZE, x*SIZE+SIZE, y*SIZE+SIZE, fill="lime")

        # Game Over message
        if self.game_over:
            self.canvas.create_text(
                WIDTH*SIZE//2,
                HEIGHT*SIZE//2,
                text="GAME OVER\nPress R to Restart",
                fill="white",
                font=("Arial", 18)
            )


# --- RUN GAME ---
root = tk.Tk()
game = SnakeGame(root)
root.mainloop()
