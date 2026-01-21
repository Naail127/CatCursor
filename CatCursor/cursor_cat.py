import tkinter as tk
import random
import math
import pyautogui
import platform

class ThiefCat:
    def __init__(self):
        self.window = tk.Tk()
        self.window.overrideredirect(True)
        self.window.attributes('-topmost', True)

        # OS-Specific Transparency Setup
        if platform.system() == 'Darwin':  # macOS
            # Mac requires this specific background color for transparency
            self.window.config(bg='systemTransparent')
            self.window.wm_attributes("-transparent", True)
        else:
            # Windows
            self.window.config(bg='white')
            self.window.attributes('-transparentcolor', 'white')

        # Screen dimensions
        self.screen_w = self.window.winfo_screenwidth()
        self.screen_h = self.window.winfo_screenheight()

        # Cat State
        self.width = 100
        self.height = 100
        self.x = 500
        self.y = 500
        self.state = "CHASING"  # States: CHASING, CARRYING, IDLE
        self.target_pos = (0, 0)

        # Canvas
        self.canvas = tk.Canvas(self.window, width=self.width, height=self.height,
                                bg='white', highlightthickness=0)
        self.canvas.pack()

        # 2. Draw the Cat
        # Body
        self.body = self.canvas.create_oval(20, 40, 80, 90, fill='black')
        # Ears
        self.ear_l = self.canvas.create_polygon(25, 45, 35, 20, 45, 45, fill='black')
        self.ear_r = self.canvas.create_polygon(55, 45, 65, 20, 75, 45, fill='black')
        # Eyes
        self.eye_l = self.canvas.create_oval(35, 55, 45, 65, fill='yellow')
        self.eye_r = self.canvas.create_oval(55, 55, 65, 65, fill='yellow')
        # Mouth (Hidden by default)
        self.mouth = self.canvas.create_arc(40, 70, 60, 85, start=0, extent=-180, fill='red', state='hidden')

        # Start Loop
        self.update_loop()
        self.window.mainloop()

    def update_loop(self):
        # Current mouse position
        mouse_x, mouse_y = pyautogui.position()

        # Center of the cat
        cat_center_x = self.x + 50
        cat_center_y = self.y + 50

        # Logic based on state
        if self.state == "CHASING":
            # Calculate distance to mouse
            dx = mouse_x - cat_center_x
            dy = mouse_y - cat_center_y
            distance = math.sqrt(dx ** 2 + dy ** 2)

            # Move towards mouse
            speed = 0.08
            self.x += dx * speed
            self.y += dy * speed

            # Check if caught
            if distance < 30:
                self.start_heist()

        elif self.state == "CARRYING":
            # Move towards random "stash" spot
            dest_x, dest_y = self.target_pos
            dx = dest_x - cat_center_x
            dy = dest_y - cat_center_y
            distance = math.sqrt(dx ** 2 + dy ** 2)

            speed = 0.15  # Move faster when carrying
            self.x += dx * speed
            self.y += dy * speed

            # FORCE MOUSE TO FOLLOW CAT
            # This is the "taking" part
            pyautogui.moveTo(int(cat_center_x), int(cat_center_y))

            # Drop if reached destination
            if distance < 20:
                self.drop_mouse()

        # Update Window Position
        self.window.geometry(f'{self.width}x{self.height}+{int(self.x)}+{int(self.y)}')

        # Loop (20ms = 50 FPS)
        self.window.after(20, self.update_loop)

    def start_heist(self):
        """Cat catches mouse and picks a random spot to drag it to"""
        self.state = "CARRYING"
        # Pick a random spot on screen
        self.target_pos = (random.randint(100, self.screen_w - 100),
                           random.randint(100, self.screen_h - 100))

        # Visuals: Angry Eyes and Mouth
        self.canvas.itemconfig(self.eye_l, fill='red')
        self.canvas.itemconfig(self.eye_r, fill='red')
        self.canvas.itemconfig(self.mouth, state='normal')

    def drop_mouse(self):
        """Cat releases the mouse"""
        self.state = "CHASING"

        # Visuals: Reset
        self.canvas.itemconfig(self.eye_l, fill='yellow')
        self.canvas.itemconfig(self.eye_r, fill='yellow')
        self.canvas.itemconfig(self.mouth, state='hidden')

        # Teleport cat slightly away so it doesn't instantly grab it again
        self.x -= 100
        self.y -= 100


if __name__ == "__main__":
    # Fail-safe: Slam mouse to top-left corner to kill script if it goes rogue
    pyautogui.FAILSAFE = True
    ThiefCat()