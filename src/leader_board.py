import tkinter as tk
from tkinter import ttk
from src import scoreboard_file, menu

class Leaders:
    """Leader table that connects scoreboardfile and menu"""
    score_table = ttk.Treeview(
        menu.scoreboard_frame,
        columns=("place", "player", "score"),
        show="headings",
        height=5,
    )
    score_table.heading('place', text = 'Place')
    score_table.heading('player', text = 'Player')
    score_table.heading('score', text = 'Score')

    score_table.column("place", width=80, anchor="center")
    score_table.column("player", width=100)
    score_table.column("score", width=80, anchor="e")

    score_table.pack(padx=12, pady=12)
