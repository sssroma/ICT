import tkinter as tk
from tkinter import messagebox
import random
import string

state = {
    "grid_size": 4,
    "moves": 0,
    "seconds": 0,
    "timer_id": None,
    "game_started": False,
    "locked": False,
    "values": [],
    "buttons": [],
    "first_card": None,
    "second_card": None,
    "matched_pairs": 0,
}

root = tk.Tk()
root.title("Найди пару")
root.resizable(False, False)
root.configure(bg="#F8FAFC")


def update_timer():
    state["seconds"] += 1
    mins, secs = divmod(state["seconds"], 60)
    time_label.config(text=f"Время: {mins:02d}:{secs:02d}")
    state["timer_id"] = root.after(1000, update_timer)


def hide_cards():
    idx1 = state["first_card"]
    idx2 = state["second_card"]
    buttons = state["buttons"]

    if idx1 is not None:
        buttons[idx1].config(text="", bg="#E2E8F0")
    if idx2 is not None:
        buttons[idx2].config(text="", bg="#E2E8F0")

    state["first_card"] = None
    state["second_card"] = None
    state["locked"] = False


def check_match():
    idx1 = state["first_card"]
    idx2 = state["second_card"]
    values = state["values"]
    buttons = state["buttons"]
    size = state["grid_size"]

    if values[idx1] == values[idx2]:
        buttons[idx1].config(
            state="disabled", disabledforeground="#1D4ED8", bg="#DBEAFE"
        )
        buttons[idx2].config(
            state="disabled", disabledforeground="#1D4ED8", bg="#DBEAFE"
        )
        state["first_card"] = None
        state["second_card"] = None
        state["matched_pairs"] += 1

        if state["matched_pairs"] == (size * size) // 2:
            if state["timer_id"] is not None:
                root.after_cancel(state["timer_id"])
            mins, secs = divmod(state["seconds"], 60)
            messagebox.showinfo(
                "Победа!",
                f"Вы нашли все пары!\nХодов: {state['moves']}\nВремя: {mins:02d}:{secs:02d}",
            )
    else:
        state["locked"] = True
        state["timer_id"] = root.after(1000, hide_cards)


def on_card_click(idx):
    buttons = state["buttons"]

    if state["locked"] or idx == state["first_card"]:
        return
    if buttons[idx]["state"] == "disabled":
        return

    if not state["game_started"]:
        state["game_started"] = True
        state["timer_id"] = root.after(1000, update_timer)

    buttons[idx].config(text=state["values"][idx], bg="#EFF6FF")

    if state["first_card"] is None:
        state["first_card"] = idx
    else:
        state["second_card"] = idx
        state["moves"] += 1
        moves_label.config(text=f"Ходы: {state['moves']}")
        check_match()


def new_game(size):
    if state["timer_id"] is not None:
        root.after_cancel(state["timer_id"])
        state["timer_id"] = None

    state["grid_size"] = size
    state["moves"] = 0
    state["seconds"] = 0
    state["game_started"] = False
    state["locked"] = False
    state["first_card"] = None
    state["second_card"] = None
    state["matched_pairs"] = 0

    moves_label.config(text="Ходы: 0")
    time_label.config(text="Время: 00:00")

    for widget in board_frame.winfo_children():
        widget.destroy()
    state["buttons"].clear()

    total_cards = size * size
    num_pairs = total_cards // 2
    symbols_pool = list(string.ascii_uppercase + string.digits)
    chosen_symbols = symbols_pool[:num_pairs] * 2
    random.shuffle(chosen_symbols)
    state["values"] = chosen_symbols

    btn_width = 5 if size == 4 else 4
    btn_height = 2 if size == 4 else 1
    font_size = 16 if size == 4 else 13

    for idx in range(total_cards):
        row, col = divmod(idx, size)
        btn = tk.Button(
            board_frame,
            text="",
            width=btn_width,
            height=btn_height,
            font=("Arial", font_size, "bold"),
            bg="#E2E8F0",
            activebackground="#CBD5E1",
            fg="#2563EB",
            relief="flat",
            cursor="hand2",
            command=lambda i=idx: on_card_click(i),
        )
        btn.grid(row=row, column=col, padx=5, pady=5)
        state["buttons"].append(btn)


control_frame = tk.Frame(root, bg="#F8FAFC", pady=10, padx=15)
control_frame.pack(fill="x")

tk.Label(
    control_frame,
    text="Поле:",
    font=("Arial", 10, "bold"),
    bg="#F8FAFC",
    fg="#334155",
).pack(side="left")

btn_style = {
    "font": ("Arial", 9, "bold"),
    "bg": "#E2E8F0",
    "fg": "#1E293B",
    "relief": "flat",
    "padx": 8,
    "pady": 3,
    "cursor": "hand2",
}

tk.Button(
    control_frame, text="4×4", command=lambda: new_game(4), **btn_style
).pack(side="left", padx=5)

tk.Button(
    control_frame, text="6×6", command=lambda: new_game(6), **btn_style
).pack(side="left")

tk.Button(
    control_frame,
    text="Заново",
    command=lambda: new_game(state["grid_size"]),
    font=("Arial", 9, "bold"),
    bg="#3B82F6",
    fg="white",
    relief="flat",
    padx=10,
    pady=3,
    cursor="hand2",
).pack(side="right")

stats_frame = tk.Frame(root, bg="#F8FAFC", pady=5, padx=15)
stats_frame.pack(fill="x")

moves_label = tk.Label(
    stats_frame,
    text="Ходы: 0",
    font=("Arial", 11, "bold"),
    bg="#F8FAFC",
    fg="#334155",
)
moves_label.pack(side="left")

time_label = tk.Label(
    stats_frame,
    text="Время: 00:00",
    font=("Arial", 11, "bold"),
    bg="#F8FAFC",
    fg="#334155",
)
time_label.pack(side="right")

board_frame = tk.Frame(root, bg="#F8FAFC", padx=15, pady=15)
board_frame.pack()

new_game(8)
root.mainloop()