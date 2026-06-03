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

import flet as ft
import random
import copy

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
        empty_cells = [(i, j) for i in range(GRID_SIZE) for j in range(GRID_SIZE) if self.board[i][j] == 0]
        if empty_cells:
            i, j = random.choice(empty_cells)
            self.board[i][j] = 2 if random.random() < 0.9 else 4

    def move_left(self):
        """Move tiles left and merge if possible. Returns True if board changed."""
        moved = False
        for i in range(GRID_SIZE):
            # Remove zeros and merge adjacent equal numbers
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
            # Pad with zeros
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

        # Test each direction
        directions = [self.move_left, self.move_right, self.move_up, self.move_down]
        for move_func in directions:
            move_func()
            if self.board != original_board:
                # Restore and return True
                self.board = original_board
                self.score = original_score
                return True
            # Restore for next test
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


def main(page: ft.Page):
    """Main function to set up the Flet UI and game logic."""
    # Configure page
    page.title = "2048 Game"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 500
    page.window.height = 600
    page.window.resizable = True

    # Initialize game
    game = Game2048()

    # UI elements
    score_text = ft.Text(f"Score: {game.score}", size=24, weight=ft.FontWeight.BOLD)
    grid = ft.Column(spacing=5)

    def update_grid():
        """Update the grid display and check for game over."""
        grid.controls.clear()
        for i in range(GRID_SIZE):
            row = ft.Row(spacing=5, alignment=ft.MainAxisAlignment.CENTER)
            for j in range(GRID_SIZE):
                value = game.board[i][j]
                color = TILE_COLORS.get(value, "#3C3A32")
                text_color = TEXT_COLORS.get(value, "#F9F6F2")
                tile = ft.Container(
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
                row.controls.append(tile)
            grid.controls.append(row)
        score_text.value = f"Score: {game.score}"
        # Check for game over
        if game.is_game_over() and not game.game_over:
            game.game_over = True
            dialog = ft.AlertDialog(
                modal=True,
                title=ft.Text("游戏结束"),
                content=ft.Text(f"你的分数为：{game.score}"),
                actions=[ft.TextButton("确认", on_click=lambda e: close_dialog())],
            )
            page.show_dialog(dialog=dialog)
            dialog.open = True
            page.update()
        page.update()

    def close_dialog():
        """Close the game over dialog."""
        page.pop_dialog()

    def restart_game():
        """Restart the game."""
        game.reset()
        update_grid()
        page.pop_dialog()

    def on_keyboard(e: ft.KeyboardEvent):
        """Handle keyboard input for moving tiles."""
        if game.game_over:
            return

        moved = False
        if e.key == "Arrow Left":
            moved = game.move_left()
        elif e.key == "Arrow Right":
            moved = game.move_right()
        elif e.key == "Arrow Up":
            moved = game.move_up()
        elif e.key == "Arrow Down":
            moved = game.move_down()

        if moved:
            game.add_random_tile()

        update_grid()

    # Set up event handlers
    page.on_keyboard_event = on_keyboard

    # Create restart button
    restart_button = ft.Button("Restart", on_click=lambda e: restart_game())

    # Add main layout
    page.add(
        ft.Container(
            content=ft.Column(
                [
                    ft.Row([score_text], alignment=ft.MainAxisAlignment.CENTER),
                    grid,
                    ft.Row([restart_button], alignment=ft.MainAxisAlignment.CENTER),
                ],
                spacing=20,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            padding=20,
            bgcolor="#FAF8EF",
            expand=True,
        )
    )

    # Initial grid update
    update_grid()


# Run the app
ft.run(main)
