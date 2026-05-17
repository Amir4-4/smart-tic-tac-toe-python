import tkinter as tk
from tkinter import messagebox

class TicTacToeMinimaxAI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tic-Tac-Toe AI – Minimax Algorithm")
        self.window.geometry("700x650")
        self.window.configure(bg="#1a1a2e")

        self.board = [''] * 9
        self.game_over = False

        # Minimax statistics
        self.nodes_expanded = 0
        self.max_depth = 0

        self.create_gui()

    # ================= GUI =================
    def create_gui(self):
        tk.Label(
            self.window,
            text="🎮 Tic-Tac-Toe using Minimax AI",
            font=("Arial", 22, "bold"),
            bg="#1a1a2e",
            fg="#00d4ff"
        ).pack(pady=15)

        self.info_label = tk.Label(
            self.window,
            text="You are X | AI is O",
            font=("Arial", 12),
            bg="#1a1a2e",
            fg="white"
        )
        self.info_label.pack(pady=5)

        board_frame = tk.Frame(self.window, bg="#1a1a2e")
        board_frame.pack(pady=20)

        self.buttons = []
        for i in range(9):
            btn = tk.Button(
                board_frame,
                text="",
                font=("Arial", 32, "bold"),
                width=5,
                height=2,
                bg="#0f3460",
                fg="white",
                command=lambda i=i: self.human_move(i)
            )
            btn.grid(row=i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(btn)

        self.stats_label = tk.Label(
            self.window,
            text="Nodes Expanded: 0 | Max Depth: 0",
            font=("Arial", 12),
            bg="#1a1a2e",
            fg="#00d4ff"
        )
        self.stats_label.pack(pady=10)

        tk.Button(
            self.window,
            text="🔄 New Game",
            font=("Arial", 12, "bold"),
            bg="#00d4ff",
            fg="#1a1a2e",
            command=self.reset_game
        ).pack(pady=10)

    # ================= GAME LOGIC =================
    def human_move(self, pos):
        if self.board[pos] == '' and not self.game_over:
            self.board[pos] = 'X'
            self.buttons[pos].config(text='X', fg="#00d4ff", state="disabled")

            if self.check_winner('X'):
                self.end_game("You Win!")
                return
            if '' not in self.board:
                self.end_game("Draw!")
                return

            self.info_label.config(text="AI is thinking...")
            self.window.update()
            self.ai_move()

    def ai_move(self):
        self.nodes_expanded = 0
        self.max_depth = 0

        best_score = -float('inf')
        best_move = None

        for i in range(9):
            if self.board[i] == '':
                self.board[i] = 'O'
                score = self.minimax(False, 1, -float('inf'), float('inf'))
                self.board[i] = ''

                if score > best_score:
                    best_score = score
                    best_move = i

        self.board[best_move] = 'O'
        self.buttons[best_move].config(text='O', fg="#e94560", state="disabled")

        self.stats_label.config(
            text=f"Nodes Expanded: {self.nodes_expanded} | Max Depth: {self.max_depth}"
        )

        if self.check_winner('O'):
            self.end_game("AI Wins!")
            return
        if '' not in self.board:
            self.end_game("Draw!")
            return

        self.info_label.config(text="Your turn!")

    # ================= MINIMAX =================
    def minimax(self, is_max, depth, alpha, beta):
        self.nodes_expanded += 1
        self.max_depth = max(self.max_depth, depth)

        if self.check_winner('O'):
            return 10 - depth
        if self.check_winner('X'):
            return depth - 10
        if '' not in self.board:
            return 0

        if is_max:
            best = -float('inf')
            for i in range(9):
                if self.board[i] == '':
                    self.board[i] = 'O'
                    val = self.minimax(False, depth + 1, alpha, beta)
                    self.board[i] = ''
                    best = max(best, val)
                    alpha = max(alpha, val)
                    if beta <= alpha:
                        break
            return best
        else:
            best = float('inf')
            for i in range(9):
                if self.board[i] == '':
                    self.board[i] = 'X'
                    val = self.minimax(True, depth + 1, alpha, beta)
                    self.board[i] = ''
                    best = min(best, val)
                    beta = min(beta, val)
                    if beta <= alpha:
                        break
            return best

    # ================= HELPERS =================
    def check_winner(self, player):
        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        return any(all(self.board[i] == player for i in line) for line in wins)

    def end_game(self, msg):
        self.game_over = True
        messagebox.showinfo("Game Over", msg)

    def reset_game(self):
        self.board = [''] * 9
        self.game_over = False
        self.nodes_expanded = 0
        self.max_depth = 0

        for btn in self.buttons:
            btn.config(text="", state="normal", bg="#0f3460")

        self.info_label.config(text="You are X | AI is O")
        self.stats_label.config(text="Nodes Expanded: 0 | Max Depth: 0")

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    TicTacToeMinimaxAI().run()
