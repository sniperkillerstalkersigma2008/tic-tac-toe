import tkinter as tk
from tkinter import messagebox
import random

# --- Настройки тем и символов ---
THEMES = {
    "Обычная": {
        "bg": "#FFFFFF", 
        "fg": "#000000", 
        "btn_bg": "#F0F0F0",
        "btn_active": "#E0E0E0", 
        "x_symbol": "X", 
        "o_symbol": "O",
        "name": "Обычная"
    },
    "Неон": {
        "bg": "#0A0F0F", 
        "fg": "#00FFAA", 
        "btn_bg": "#1F2A2A",
        "btn_active": "#2A3A3A", 
        "x_symbol": "✖", 
        "o_symbol": "◉",
        "name": "Неон"
    },
    "Тропик": {
        "bg": "#FDF5E6", 
        "fg": "#D44A2E", 
        "btn_bg": "#FFE4C4",
        "btn_active": "#FFCBA4", 
        "x_symbol": "🌴", 
        "o_symbol": "🍍",
        "name": "Тропик"
    },
    "Море": {
        "bg": "#E0F2FE", 
        "fg": "#005A8C", 
        "btn_bg": "#B8E2F2",
        "btn_active": "#9AD0E8", 
        "x_symbol": "⚓", 
        "o_symbol": "🐟",
        "name": "Море"
    }
}

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Крестики-Нолики")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Переменные игры
        self.current_player = "X"
        self.board = [""] * 9
        self.game_mode = "pvp"
        self.game_over = False
        self.scores = {"X": 0, "O": 0, "Ничья": 0}
        self.current_theme = "Обычная"
        
        # Создание интерфейса
        self.create_widgets()
        self.apply_theme()
    
    def create_widgets(self):
        # Верхняя панель (счет)
        self.score_frame = tk.Frame(self.root)
        self.score_frame.pack(pady=10, fill="x", padx=10)
        
        self.score_label = tk.Label(self.score_frame, text="X: 0 | O: 0 | Ничья: 0", 
                                   font=("Arial", 14, "bold"))
        self.score_label.pack(side="left")
        
        # Панель управления
        control_frame = tk.Frame(self.root)
        control_frame.pack(pady=5, fill="x", padx=10)
        
        # Режим игры
        mode_frame = tk.Frame(control_frame)
        mode_frame.pack(side="left", padx=10)
        
        tk.Label(mode_frame, text="Режим:", font=("Arial", 10)).pack(side="left")
        self.mode_var = tk.StringVar(value="pvp")
        
        pvp_rb = tk.Radiobutton(mode_frame, text="2 игрока", variable=self.mode_var, 
                               value="pvp", command=self.change_mode)
        ai_rb = tk.Radiobutton(mode_frame, text="С компьютером", variable=self.mode_var, 
                              value="ai", command=self.change_mode)
        pvp_rb.pack(side="left", padx=5)
        ai_rb.pack(side="left")
        
        # Тема
        theme_frame = tk.Frame(control_frame)
        theme_frame.pack(side="right", padx=10)
        
        tk.Label(theme_frame, text="Тема:", font=("Arial", 10)).pack(side="left")
        self.theme_var = tk.StringVar(value="Обычная")
        theme_menu = tk.OptionMenu(theme_frame, self.theme_var, *THEMES.keys(), 
                                  command=self.change_theme)
        theme_menu.pack(side="left", padx=5)
        
        # Кнопки управления
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=5)
        
        self.new_game_btn = tk.Button(button_frame, text="Новая игра", 
                                     command=self.reset_board, 
                                     font=("Arial", 11), width=12)
        self.new_game_btn.pack(side="left", padx=5)
        
        self.reset_score_btn = tk.Button(button_frame, text="Сброс счета", 
                                       command=self.reset_scores,
                                       font=("Arial", 11), width=12)
        self.reset_score_btn.pack(side="left", padx=5)
        
        # Игровое поле
        self.board_frame = tk.Frame(self.root, bg="black")
        self.board_frame.pack(pady=20, expand=True)
        
        self.buttons = []
        for i in range(3):
            row = []
            for j in range(3):
                btn = tk.Button(self.board_frame, text="", 
                              font=("Arial", 32, "bold"),
                              width=3, height=1, 
                              command=lambda idx=i*3+j: self.make_move(idx))
                btn.grid(row=i, column=j, padx=2, pady=2, ipadx=10, ipady=10)
                row.append(btn)
            self.buttons.append(row)
        
        # Статус игры
        self.status_label = tk.Label(self.root, text="Ход X", 
                                    font=("Arial", 14, "bold"))
        self.status_label.pack(pady=10)
    
    def change_theme(self, theme_name):
        """Смена темы оформления и символов"""
        self.current_theme = theme_name
        self.apply_theme()
    
    def apply_theme(self):
        """Применение выбранной темы ко всем элементам"""
        theme = THEMES[self.current_theme]
        
        # Основное окно
        self.root.configure(bg=theme["bg"])
        self.score_frame.configure(bg=theme["bg"])
        
        # Обновление текста на кнопках
        for i in range(3):
            for j in range(3):
                btn = self.buttons[i][j]
                btn.configure(
                    bg=theme["btn_bg"], 
                    activebackground=theme["btn_active"],
                    fg=theme["fg"], 
                    font=("Arial", 32, "bold")
                )
                idx = i * 3 + j
                if self.board[idx] == "X":
                    btn.config(text=theme["x_symbol"])
                elif self.board[idx] == "O":
                    btn.config(text=theme["o_symbol"])
        
        # Обновление других элементов
        self.score_label.config(bg=theme["bg"], fg=theme["fg"])
        self.status_label.config(bg=theme["bg"], fg=theme["fg"])
        
        for widget in [self.new_game_btn, self.reset_score_btn]:
            widget.config(
                bg=theme["btn_bg"], 
                fg=theme["fg"], 
                activebackground=theme["btn_active"]
            )
    
    def change_mode(self):
        """Смена режима игры"""
        self.game_mode = self.mode_var.get()
        self.reset_board()
    
    def reset_scores(self):
        """Сброс счета"""
        if messagebox.askyesno("Сброс счета", "Вы уверены, что хотите обнулить счет?"):
            self.scores = {"X": 0, "O": 0, "Ничья": 0}
            self.update_score_display()
    
    def update_score_display(self):
        """Обновление отображения счета"""
        self.score_label.config(
            text=f"X: {self.scores['X']} | O: {self.scores['O']} | Ничья: {self.scores['Ничья']}"
        )
    
    def reset_board(self):
        """Сброс игрового поля"""
        self.board = [""] * 9
        self.current_player = "X"
        self.game_over = False
        
        theme = THEMES[self.current_theme]
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(
                    text="", 
                    state="normal",
                    bg=theme["btn_bg"], 
                    fg=theme["fg"]
                )
        
        self.status_label.config(text="Ход X")
    
    def make_move(self, idx):
        """Обработка хода игрока"""
        if self.game_over or self.board[idx] != "":
            return
        
        # Совершаем ход
        self.place_symbol(idx, self.current_player)
        
        # Ход компьютера (если режим AI и игра не закончена)
        if (self.game_mode == "ai" and 
            self.current_player == "O" and 
            not self.game_over):
            self.root.after(500, self.ai_move)
    
    def place_symbol(self, idx, player):
        """Размещение символа на доске"""
        theme = THEMES[self.current_theme]
        symbol = theme["x_symbol"] if player == "X" else theme["o_symbol"]
        
        self.board[idx] = player
        row, col = idx // 3, idx % 3
        self.buttons[row][col].config(text=symbol, state="disabled")
        
        # Проверка на победу/ничью
        winner = self.check_winner()
        if winner:
            self.game_over = True
            if winner in ["X", "O"]:
                self.scores[winner] += 1
                self.status_label.config(text=f"Победил {winner}!")
                self.highlight_winner(winner)
            self.update_score_display()
        elif "" not in self.board:
            self.game_over = True
            self.scores["Ничья"] += 1
            self.update_score_display()
            self.status_label.config(text="Ничья!")
        else:
            # Смена игрока
            self.current_player = "O" if self.current_player == "X" else "X"
            self.status_label.config(text=f"Ход {self.current_player}")
    
    def ai_move(self):
        """Ход компьютера"""
        if self.game_over:
            return
        
        # Поиск свободных клеток
        empty_cells = [i for i, cell in enumerate(self.board) if cell == ""]
        if empty_cells:
            # Простой AI: случайный ход
            move = random.choice(empty_cells)
            self.make_move(move)
    
    def check_winner(self):
        """Проверка победителя"""
        win_combinations = [
            [0,1,2], [3,4,5], [6,7,8],  # строки
            [0,3,6], [1,4,7], [2,5,8],  # столбцы
            [0,4,8], [2,4,6]            # диагонали
        ]
        
        for combo in win_combinations:
            if (self.board[combo[0]] == self.board[combo[1]] == 
                self.board[combo[2]] != ""):
                return self.board[combo[0]]
        return None
    
    def highlight_winner(self, winner):
        """Подсветка выигрышной комбинации"""
        win_combinations = [
            [0,1,2], [3,4,5], [6,7,8],
            [0,3,6], [1,4,7], [2,5,8],
            [0,4,8], [2,4,6]
        ]
        
        for combo in win_combinations:
            if (self.board[combo[0]] == self.board[combo[1]] == 
                self.board[combo[2]] == winner):
                for idx in combo:
                    row, col = idx // 3, idx % 3
                    self.buttons[row][col].config(
                        bg="#90EE90" if winner == "X" else "#FFB6C1"
                    )
                break

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()