import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from game_logic import TicTacToe
from ai_v2 import get_ai_move
from storage import load_scores, save_scores

ctk.set_appearance_mode('dark')
ctk.set_default_color_theme('dark-blue')
BG = '#0B0F19'
PANEL = '#171F30'
CELL = '#1E293B'
CELL_HOVER = '#2A384F'
CYAN = '#38BDF8'
PURPLE = '#A78BFA'
WHITE = '#F8FAFC'
SECONDARY = '#CBD5E1'
MUTED = '#94A3B8'
BORDER = '#263248'
FONT = 'Segoe UI'


class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        root.title('Tic-Tac-Toe | Version 2.0')
        root.geometry('820x880')
        root.minsize(480, 660)
        root.configure(fg_color=BG)
        root.protocol('WM_DELETE_WINDOW', self.on_close)
        self.game = TicTacToe()
        self.mode = tk.StringVar(value='Player vs Computer')
        self.difficulty = tk.StringVar(value='Hard')
        self.scores = load_scores()
        self.game_over = False
        self.ai_job = None
        self.resize_job = None
        self.board_size = 0
        self.board_buttons = []
        self.cell_font = ctk.CTkFont(family=FONT, size=42, weight='bold')
        self.create_interface()
        self.update_scores()
        self.update_board()
        self.schedule_board_resize()

    def create_interface(self):
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(4, weight=1)
        header = ctk.CTkFrame(self.root, fg_color='transparent')
        header.grid(row=0, column=0, sticky='ew', padx=24, pady=(16, 4))
        title_row = ctk.CTkFrame(header, fg_color='transparent')
        title_row.pack()
        ctk.CTkLabel(title_row, text='TIC TAC TOE', font=(FONT, 28, 'bold'), text_color=WHITE).pack(side='left')
        settings = ctk.CTkFrame(self.root, fg_color=PANEL, corner_radius=14, border_width=1, border_color=BORDER)
        settings.grid(row=1, column=0, sticky='ew', padx=24, pady=6)
        for col, title in enumerate(('GAME MODE', 'AI DIFFICULTY')):
            settings.grid_columnconfigure(col, weight=1)
            ctk.CTkLabel(settings, text=title, text_color=MUTED, font=(FONT, 10, 'bold')).grid(row=0, column=col, sticky='w', padx=14, pady=(10, 4))
        options = dict(height=36, corner_radius=9, fg_color=CELL, button_color='#2D3B52', button_hover_color=CELL_HOVER, dropdown_fg_color=PANEL, dropdown_hover_color=CELL_HOVER, text_color=WHITE, font=(FONT, 12, 'bold'))
        self.mode_menu = ctk.CTkOptionMenu(settings, values=['Player vs Computer', 'Player vs Player'], variable=self.mode, command=self.change_mode, **options)
        self.mode_menu.grid(row=1, column=0, sticky='ew', padx=(14, 7), pady=(0, 12))
        self.difficulty_menu = ctk.CTkOptionMenu(settings, values=['Easy', 'Medium', 'Hard'], variable=self.difficulty, command=lambda _: self.new_game(), **options)
        self.difficulty_menu.grid(row=1, column=1, sticky='ew', padx=(7, 14), pady=(0, 12))
        scoreboard = ctk.CTkFrame(self.root, fg_color='transparent')
        scoreboard.grid(row=2, column=0, sticky='ew', padx=20, pady=4)
        self.score_labels = {}
        for col, (key, title, color) in enumerate([('X', 'PLAYER X', CYAN), ('Draw', 'DRAWS', SECONDARY), ('O', 'PLAYER O', PURPLE)]):
            scoreboard.grid_columnconfigure(col, weight=1, uniform='scores')
            card = ctk.CTkFrame(scoreboard, fg_color=PANEL, corner_radius=13, border_width=1, border_color=BORDER)
            card.grid(row=0, column=col, sticky='ew', padx=4)
            ctk.CTkLabel(card, text=title, font=(FONT, 10, 'bold'), text_color=MUTED).pack(pady=(9, 1))
            label = ctk.CTkLabel(card, text='0', font=(FONT, 24, 'bold'), text_color=color)
            label.pack(pady=(0, 9))
            self.score_labels[key] = label
        status = ctk.CTkFrame(self.root, fg_color=PANEL, corner_radius=999, border_width=1, border_color=BORDER)
        status.grid(row=3, column=0, pady=(8, 4))
        self.status_label = ctk.CTkLabel(status, text='', font=(FONT, 12, 'bold'), text_color=CYAN)
        self.status_label.pack(padx=18, pady=6)
        self.board_host = ctk.CTkFrame(self.root, fg_color='transparent')
        self.board_host.grid(row=4, column=0, sticky='nsew', padx=24, pady=8)
        self.board_frame = ctk.CTkFrame(self.board_host, fg_color='transparent', corner_radius=0, width=420, height=420)
        self.board_frame.grid_propagate(False)
        self.board_frame.place(relx=.5, rely=.5, anchor='center')
        for i in range(3):
            self.board_frame.grid_rowconfigure(i, weight=1, uniform='rows')
            self.board_frame.grid_columnconfigure(i, weight=1, uniform='cols')
        for i in range(9):
            button = ctk.CTkButton(self.board_frame, text=' ', width=128, height=128, font=self.cell_font, fg_color=CELL, hover_color=CELL_HOVER, text_color=WHITE, corner_radius=14, border_width=1, border_color=BORDER, command=lambda p=i: self.player_move(p))
            button.grid(row=i//3, column=i%3, sticky='nsew', padx=6, pady=6)
            self.board_buttons.append(button)
        self.board_host.bind('<Configure>', self.schedule_board_resize)
        controls = ctk.CTkFrame(self.root, fg_color='transparent')
        controls.grid(row=5, column=0, pady=(8, 4))
        ctk.CTkButton(controls, text='↻  NEW ROUND', width=150, height=40, corner_radius=10, fg_color='#8B5CF6', hover_color='#7C3AED', text_color=WHITE, font=(FONT, 12, 'bold'), command=self.new_game).pack(side='left', padx=6)
        ctk.CTkButton(controls, text='RESET SCORES', width=136, height=40, corner_radius=10, fg_color=PANEL, hover_color=CELL_HOVER, text_color=SECONDARY, border_width=1, border_color=BORDER, font=(FONT, 11, 'bold'), command=self.reset_scores).pack(side='left', padx=6)
        ctk.CTkLabel(self.root, text='PYTHON  •  CUSTOMTKINTER  •  MINIMAX ALGORITHM', font=(FONT, 10), text_color=MUTED).grid(row=6, column=0, pady=(2, 12))

    def schedule_board_resize(self, event=None):
        if self.resize_job is not None:
            self.root.after_cancel(self.resize_job)
        self.resize_job = self.root.after(40, self.sync_board_size)

    def sync_board_size(self):
        self.resize_job = None
        size = min(self.board_host.winfo_width()-24, self.board_host.winfo_height()-32, 432)
        size = size//3*3
        if size < 90 or size == self.board_size:
            return
        self.board_size = size
        self.board_frame.configure(width=size, height=size)
        cell = max(18, size//3-12)
        for button in self.board_buttons:
            button.configure(width=cell, height=cell)
        self.cell_font.configure(size=max(18, min(50, int(cell*.44))))

    def change_mode(self, choice):
        self.difficulty_menu.configure(state='normal' if choice == 'Player vs Computer' else 'disabled')
        self.new_game()

    def player_move(self, position):
        if self.game_over or (self.mode.get() == 'Player vs Computer' and self.game.current_player != 'X'):
            return
        if not self.game.make_move(position):
            return
        self.update_board()
        self.check_game_result()
        if not self.game_over and self.mode.get() == 'Player vs Computer' and self.game.current_player == 'O':
            self.status_label.configure(text='COMPUTER IS THINKING...', text_color=PURPLE)
            self.ai_job = self.root.after(300, self.computer_move)

    def computer_move(self):
        self.ai_job = None
        if self.game_over or self.mode.get() != 'Player vs Computer' or self.game.current_player != 'O':
            return
        move = get_ai_move(self.game.board, self.difficulty.get())
        if move is not None and self.game.make_move(move):
            self.update_board()
            self.check_game_result()

    def update_board(self):
        can_hover = not self.game_over and (self.mode.get() != 'Player vs Computer' or self.game.current_player == 'X')
        for i, button in enumerate(self.board_buttons):
            symbol = self.game.board[i]
            if symbol == 'X':
                button.configure(text='X', text_color=CYAN, fg_color='#162A38', border_color='#26495E', hover=False)
            elif symbol == 'O':
                button.configure(text='O', text_color=PURPLE, fg_color='#231D3A', border_color='#3B315E', hover=False)
            else:
                button.configure(text=' ', text_color=WHITE, fg_color=CELL, border_color=BORDER, hover=can_hover)
        if not self.game_over:
            player = self.game.current_player
            if self.mode.get() == 'Player vs Computer':
                message = 'YOUR TURN  •  PLAYER X' if player == 'X' else 'COMPUTER IS THINKING...'
            else:
                message = f"PLAYER {player}'S TURN"
            self.status_label.configure(text=message, text_color=CYAN if player == 'X' else PURPLE)

    def check_game_result(self):
        if self.game_over:
            return
        winner = self.game.check_winner()
        if not winner and not self.game.is_draw():
            return
        self.game_over = True
        self.scores[winner or 'Draw'] += 1
        self.update_scores()
        self.update_board()
        if winner:
            color = CYAN if winner == 'X' else PURPLE
            for position in self.game.get_winning_line():
                self.board_buttons[position].configure(fg_color='#133842' if winner == 'X' else '#2B204A', border_color=color, text_color=color)
            if self.mode.get() == 'Player vs Computer':
                message = 'VICTORY  •  YOU DEFEATED THE AI' if winner == 'X' else 'DEFEAT  •  COMPUTER WINS'
            else:
                message = f'MATCH OVER  •  PLAYER {winner} WINS'
        else:
            message, color = 'DRAW GAME  •  EVEN MATCH', '#FBBF24'
        self.status_label.configure(text=message, text_color=color)
        self.persist_scores()

    def update_scores(self):
        for key, label in self.score_labels.items():
            label.configure(text=str(self.scores[key]))

    def persist_scores(self):
        if not save_scores(self.scores):
            messagebox.showwarning('Scores', 'Could not save scores to disk.', parent=self.root)

    def reset_scores(self):
        if messagebox.askyesno('Reset Scores', 'Reset all counters to zero?', parent=self.root):
            self.scores = {'X': 0, 'O': 0, 'Draw': 0}
            self.update_scores()
            self.new_game()
            self.persist_scores()

    def new_game(self):
        if self.ai_job is not None:
            self.root.after_cancel(self.ai_job)
            self.ai_job = None
        self.game.reset()
        self.game_over = False
        self.update_board()

    def on_close(self):
        for job in (self.ai_job, self.resize_job):
            if job is not None:
                self.root.after_cancel(job)
        self.root.destroy()


if __name__ == '__main__':
    root = ctk.CTk()
    app = TicTacToeApp(root)
    root.mainloop()
