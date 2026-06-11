"""
2048 Game Implementation using Flet

A simple 2048 game with a 4x4 grid where players combine tiles by sliding them
in four directions. The goal is to reach the 2048 tile.

Features:
- Keyboard controls (arrow keys)
- Score tracking
- Game over detection
- Restart functionality
- Aesthetic UI with color-coded tiles
"""

import copy
import random

import flet as ft

# Game configuration
GRID_SIZE = 4  # Size of the game grid (4x4)
INITIAL_TILES = 2  # Number of tiles to start with

# Tile colors for different values
TILE_COLORS = {
    0: "#CDC1B4",  # Empty tile
    2: "#EEE4DA",
    4: "#EDE0C8",
    8: "#F2B179",
    16: "#F59563",
    32: "#F67C5F",
    64: "#F65E3B",
    128: "#EDCF72",
    256: "#EDCC61",
    512: "#EDC850",
    1024: "#EDC53F",
    2048: "#EDC22E",
}

# Text colors for tile numbers
TEXT_COLORS = {
    0: "#776E65",
    2: "#776E65",
    4: "#776E65",
    8: "#F9F6F2",
    16: "#F9F6F2",
    32: "#F9F6F2",
    64: "#F9F6F2",
    128: "#F9F6F2",
    256: "#F9F6F2",
    512: "#F9F6F2",
    1024: "#F9F6F2",
    2048: "#F9F6F2",
}


class Game2048:
    """Main game logic for 2048."""

    def __init__(self):
        """Initialize the game board and start a new game."""
        self.board = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.score = 0
        self.game_over = False
        self.initialize_board()

    def initialize_board(self):
        """Add initial tiles to start the game."""
        for _ in range(INITIAL_TILES):
            self.add_random_tile()

    def add_random_tile(self):
        """Add a random tile (2 or 4) to an empty cell."""
        empty_cells = [
            (i, j)
            for i in range(GRID_SIZE)
            for j in range(GRID_SIZE)
            if self.board[i][j] == 0
        ]
        if empty_cells:
            i, j = random.choice(empty_cells)
            self.board[i][j] = 2 if random.random() < 0.9 else 4

    def move_left(self):
        """Move tiles left and merge if possible. Returns True if board changed."""
        moved = False
        for i in range(GRID_SIZE):
            row = [x for x in self.board[i] if x != 0]
            new_row = []
            j = 0
            while j < len(row):
                if j + 1 < len(row) and row[j] == row[j + 1]:
                    new_row.append(row[j] * 2)
                    self.score += row[j] * 2
                    j += 2
                    moved = True
                else:
                    new_row.append(row[j])
                    j += 1
            new_row += [0] * (GRID_SIZE - len(new_row))
            if new_row != self.board[i]:
                moved = True
            self.board[i] = new_row
        return moved

    def move_right(self):
        """Move tiles right by reversing, moving left, then reversing back."""
        self.reverse_board()
        moved = self.move_left()
        self.reverse_board()
        return moved

    def move_up(self):
        """Move tiles up by transposing, moving left, then transposing back."""
        self.transpose_board()
        moved = self.move_left()
        self.transpose_board()
        return moved

    def move_down(self):
        """Move tiles down by transposing, moving right, then transposing back."""
        self.transpose_board()
        moved = self.move_right()
        self.transpose_board()
        return moved

    def reverse_board(self):
        """Reverse each row of the board."""
        for i in range(GRID_SIZE):
            self.board[i].reverse()

    def transpose_board(self):
        """Transpose the board (swap rows and columns)."""
        self.board = [list(row) for row in zip(*self.board)]

    def can_move(self):
        """Check if any move is possible by trying all directions."""
        original_board = copy.deepcopy(self.board)
        original_score = self.score

        directions = [self.move_left, self.move_right, self.move_up, self.move_down]
        for move_func in directions:
            move_func()
            if self.board != original_board:
                self.board = original_board
                self.score = original_score
                return True
            self.board = original_board
            self.score = original_score

        return False

    def is_game_over(self):
        """Check if the game is over (no moves possible)."""
        return not self.can_move()

    def reset(self):
        """Reset the game to initial state."""
        self.board = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.score = 0
        self.game_over = False
        self.initialize_board()


def copy_board(board):
    """Return a shallow copy of the board for state updates."""
    return [row[:] for row in board]


@ft.component
def Tile(value: int):
    """Render a single tile on the game board."""
    color = TILE_COLORS.get(value, "#3C3A32")
    text_color = TEXT_COLORS.get(value, "#F9F6F2")
    return ft.Container(
        content=ft.Text(
            str(value) if value != 0 else "",
            size=20 if value < 1024 else 16,
            weight=ft.FontWeight.BOLD,
            color=text_color,
            text_align=ft.TextAlign.CENTER,
        ),
        bgcolor=color,
        border_radius=10,
        alignment=ft.Alignment.CENTER,
        width=100,
        height=100,
    )


@ft.component
def GameBoard(board: list):
    """Render the 4x4 game grid from board state."""
    rows = []
    for i in range(GRID_SIZE):
        tiles = [Tile(value=board[i][j], key=f"tile-{i}-{j}") for j in range(GRID_SIZE)]
        rows.append(
            ft.Row(
                controls=tiles,
                spacing=5,
                alignment=ft.MainAxisAlignment.CENTER,
            )
        )
    return ft.Column(spacing=5, controls=rows)


@ft.component
def Game2048App():
    """Main declarative component for the 2048 game."""
    game_ref = ft.use_ref(Game2048())
    board, set_board = ft.use_state(copy_board(game_ref.current.board))
    score, set_score = ft.use_state(game_ref.current.score)
    show_dialog, set_show_dialog = ft.use_state(False)

    def sync_ui():
        """Sync reactive UI state from the game model."""
        game = game_ref.current
        set_board(copy_board(game.board))
        set_score(game.score)
        if game.is_game_over() and not game.game_over:
            game.game_over = True
            set_show_dialog(True)

    def handle_move(direction: str):
        """Apply a move and refresh UI state."""
        game = game_ref.current
        if game.game_over:
            return

        moved = False
        if direction == "left":
            moved = game.move_left()
        elif direction == "right":
            moved = game.move_right()
        elif direction == "up":
            moved = game.move_up()
        elif direction == "down":
            moved = game.move_down()

        if moved:
            game.add_random_tile()
        sync_ui()

    def restart_game(_=None):
        """Reset the game and hide the game-over dialog."""
        game_ref.current.reset()
        set_show_dialog(False)
        sync_ui()

    def on_keyboard(e: ft.KeyboardEvent):
        """Handle keyboard input for moving tiles."""
        key_map = {
            "Arrow Left": "left",
            "Arrow Right": "right",
            "Arrow Up": "up",
            "Arrow Down": "down",
        }
        direction = key_map.get(e.key)
        if direction:
            handle_move(direction)

    ft.use_effect(
        lambda: setattr(ft.context.page, "on_keyboard_event", on_keyboard),
        [],
        cleanup=lambda: setattr(ft.context.page, "on_keyboard_event", None),
    )

    dialog = None
    if show_dialog:
        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("游戏结束"),
            content=ft.Text(f"你的分数为：{score}"),
            actions=[ft.TextButton("确认", on_click=lambda _: set_show_dialog(False))],
        )
    ft.use_dialog(dialog)

    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(
                            f"Score: {score}",
                            size=24,
                            weight=ft.FontWeight.BOLD,
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
                GameBoard(board=board),
                ft.Row(
                    controls=[ft.Button("Restart", on_click=restart_game)],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            spacing=20,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
        padding=20,
        bgcolor="#FAF8EF",
        expand=True,
    )


def main(page: ft.Page):
    """Configure the page and render the declarative app."""
    page.title = "2048 Game"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 500
    page.window.height = 600
    page.window.resizable = True
    page.render(Game2048App)


ft.run(main)
