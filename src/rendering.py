"""This module provides a collection of functions for rendering entities on the CLI."""

import enum
import math

PROMPT_HEIGHT = 5


class TextAlign(enum.Enum):
    """An enum representing the alignment of text."""

    left = 0
    center = 1
    right = 2


class Color(enum.Enum):
    """An enum representing the color of text."""

    white = "\033[0m"
    black = "\033[30m"
    red = "\033[31m"
    green = "\033[32m"
    yellow = "\033[33m"
    blue = "\033[34m"
    magenta = "\033[35m"
    cyan = "\033[36m"
    light_gray = "\033[37m"
    dark_gray = "\033[90m"
    light_red = "\033[91m"
    light_green = "\033[92m"
    light_yellow = "\033[93m"
    light_blue = "\033[94m"
    light_magenta = "\033[95m"
    light_cyan = "\033[96m"
    light_white = "\033[97m"


class BoxStyle(enum.Enum):
    """An enum representing the style of a box that can be drawn on the terminal."""

    single = 0
    thick = 1
    double = 2
    rounded = 3
    full = 4
    dotted = 5


BOX_CHARACTERS = {
    0: "─│┌┐└┘├┤┬┴┼",
    1: "━┃┏┓┗┛┣┫┳┻╋",
    2: "═║╔╗╚╝╠╣╦╩╬",
    3: "─│╭╮╰╯├┤┬┴┼",
    4: "▄█▄▄███████",
    5: "░░░░░░░░░░░",
}


class Renderer:
    """A class representing a renderer that can draw text and other elements to the terminal."""

    width: int
    height: int
    color_buffer: list[list[Color]]
    character_buffer: list[list[str]]
    prompt: str

    debug_height: int

    def __full_height(self) -> int:
        """Returns the full height of the renderer, including debug and prompt areas.

        Returns:
            int: The full height of the renderer.
        """
        return self.height + self.debug_height + PROMPT_HEIGHT

    def __init__(self, width: int, height: int, debug: bool = True) -> None:
        """Initializes a new instance of the Renderer class.

        Args:
            width (int): The width of the renderer.
            height (int): The height of the renderer.
            debug (bool, optional): Whether to enable debug mode. Defaults to True.
        """
        self.debug_height = 5 if debug else 0
        self.width = width
        self.height = height
        self.color_buffer = [[Color.white for _ in range(width)] for _ in range(self.__full_height())]
        self.character_buffer = [[" " for _ in range(width)] for _ in range(self.__full_height())]

    def draw_character(self, x: int, y: int, character: str, color: Color | None = None) -> None:
        """Draws a character at the specified position with an optional color.

        If no color is provided, the character will be drawn in the same color as was previously drawn at that position.

        Args:
            x (int): The x-coordinate of the character.
            y (int): The y-coordinate of the character.
            character (str): The character to draw.
            color (Color | None, optional): The color of the character. Defaults to None.
        """
        if color is not None:
            self.color_buffer[y][x] = color
        self.character_buffer[y][x] = character

    def clear(self) -> None:
        """Clears the screen by filling it with white spaces and resetting the color buffer."""
        self.color_buffer = [[Color.white for _ in range(self.width)] for _ in range(self.__full_height())]
        self.character_buffer = [[" " for _ in range(self.width)] for _ in range(self.__full_height())]

    def draw_figure(
        self,
        x: int,
        y: int,
        figure: list[list[str]] | str,
        character: str | None = None,
        color: Color | None = None,
    ) -> None:
        """Draws a figure at the specified position.

        The figure can either be a list of list of characters to draw to the terminal in that structure,
        or it can be a multi-line string with each line representing a row of characters (in which case starting and ending newlines are ignored).

        If `character` is provided, that character will be used to draw the figure. Otherwise, the figure's characters will be used.

        Args:
            x (int): The x-coordinate of the top-left corner of the figure.
            y (int): The y-coordinate of the top-left corner of the figure.
            figure (list[list[str]] | str): The figure to draw.
            character (str | None, optional): The character to draw. Defaults to None.
            color (Color | None, optional): The color of the character. Defaults to None.
        """
        if isinstance(figure, str):
            figure = [list(row) for row in figure.strip("\n").split("\n")]
        for y_i, row in enumerate(figure):
            for x_i, symbol in enumerate(row):
                if not symbol:
                    continue
                x_full = x + x_i
                y_full = y + y_i
                self.character_buffer[y_full][x_full] = character if character is not None else symbol
                if color is not None:
                    self.color_buffer[y_full][x_full] = color

    def draw_text(
        self,
        x: int,
        y: int,
        text: str,
        color: Color | None = None,
        text_align: TextAlign = TextAlign.left,
    ) -> None:
        """Draws text at the specified position.

        Args:
            x (int): The x-coordinate of the text.
            y (int): The y-coordinate of the text.
            text (str): The text to draw.
            color (Color | None, optional): The color of the text. Defaults to None.
            text_align (TextAlign, optional): The alignment of the text. Defaults to TextAlign.left.
        """
        if text_align == TextAlign.center:
            text_width = len(text)
            x -= text_width // 2
        elif text_align == TextAlign.right:
            text_width = len(text)
            x -= text_width
        for i, symbol in enumerate(text):
            self.character_buffer[y][x + i] = symbol
            if color is not None:
                self.color_buffer[y][x + i] = color

    def draw_text_multiline(
        self,
        x: int,
        y: int,
        max_width: int,
        text: str,
        max_y: int | None = None,
        text_align: TextAlign = TextAlign.left,
        color: Color | None = None
    ) -> int:
        """Draws multiline text at the specified position.

        `max_width` indicates the maximum width of each line. The input
        text is split based on indicated newline characters, and each
        line is once again split as long as it exceeds the maximum width.

        If `max_y` is provided, the text will not be drawn beyond that y-coordinate.

        Args:
            x (int): The x-coordinate of the text.
            y (int): The y-coordinate of the text.
            max_width (int): The maximum width of each line.
            text (str): The text to draw.
            max_y (int | None, optional): The maximum y-coordinate to draw to. Defaults to None.
            text_align (TextAlign, optional): The alignment of the text. Defaults to TextAlign.left.

        Returns:
            int: The y-coordinate below the last line drawn.
        """
        lines = text.split("\n")
        while lines:
            current_line = lines.pop(0)
            if len(current_line) > max_width:
                words = current_line.split(" ")
                new_line = ""
                while words:
                    if (len(new_line) + len(words[0]) <= max_width) or (not new_line):
                        new_line += words.pop(0) + " "
                    else:
                        break
                new_line = new_line.rstrip(" ")
                lines.insert(0, " ".join(words))
                current_line = new_line
            self.draw_text(x, y, current_line, text_align=text_align, color=color)
            y += 1
            if max_y is not None and y > max_y:
                break
        return y

    def draw_box(
        self,
        x: int,
        y: int,
        width: int,
        height: int,
        box_style: BoxStyle,
        color: Color | None = None,
    ) -> None:
        """Draws a box at the specified position using box-drawing characters.

        `width` and `height` indicate the number of characters to move horizontally and vertically, respectively.
        This means that a box with `width` 5 will consist of 6 characters horizontally (the starting character and the 5 characters added to that).

        Args:
            x (int): The x-coordinate of the box.
            y (int): The y-coordinate of the box.
            width (int): The width of the box.
            height (int): The height of the box.
            box_style (BoxStyle): The style of the box.
            color (Color | None, optional): The color of the box. Defaults to None.
        """
        lines = [
            (x, y),
            (x + width, y),
            (x + width, y + height),
            (x, y + height),
        ]
        self.draw_polygon(lines, box_style, color=color)

    def draw_line(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
        box_style: BoxStyle,
        color: Color | None = None,
    ) -> None:
        """Draws a line between two points using the specified box-drawing characters.

        Args:
            x1 (int): The x-coordinate of the first point.
            y1 (int): The y-coordinate of the first point.
            x2 (int): The x-coordinate of the second point.
            y2 (int): The y-coordinate of the second point.
            box_style (BoxStyle): The style of the box.
            color (Color | None, optional): The color of the box. Defaults to None.
        """
        symbols = BOX_CHARACTERS[box_style.value]
        horizontal_character = symbols[0]
        vertical_character = symbols[1]
        horizontal = y1 == y2
        if horizontal:
            for x in range(min(x1, x2), max(x1, x2) + 1):
                self.draw_character(x, y1, horizontal_character, color)
        else:
            for y in range(min(y1, y2), max(y1, y2) + 1):
                self.draw_character(x1, y, vertical_character, color)

    def draw_polygon(
        self,
        points: list[tuple[int, int]],
        box_style: BoxStyle,
        color: Color | None = None,
    ) -> None:
        """Draws a polygon using the specified box-drawing characters.

        `points` is a list of tuples representing the vertices of the polygon.
        The polygon is closed automatically by connecting the last point to the first point.

        The algorithm tries to use the correct intersection characters on each turn by checking the direction of the turn.
        However, this is not 100% accurate.
        It will not try to use 3-way or 4-way intersection characters.

        Args:
            points (list[tuple[int, int]]): The points of the polygon.
            box_style (BoxStyle): The style of the box.
            color (Color | None, optional): The color of the box. Defaults to None.
        """
        symbols = BOX_CHARACTERS[box_style.value]
        horizontal_character = symbols[0]
        vertical_character = symbols[1]
        for i, (x1, y1) in enumerate(points):
            x2, y2 = points[(i + 1) % len(points)]
            horizontal = y1 == y2
            if horizontal:
                d = int(math.copysign(1, x2 - x1))
                for x in range(x1 + 1 * d, x2 + 1 * d, d):
                    self.draw_character(x, y1, horizontal_character, color)
            else:
                d = int(math.copysign(1, y2 - y1))
                for y in range(y1 + 1 * d, y2 + 1 * d, d):
                    self.draw_character(x1, y, vertical_character, color)
            x3, y3 = points[(i + 2) % len(points)]
            low_to_high_1 = x1 < x2 if horizontal else y1 < y2
            low_to_high_2 = y2 < y3 if horizontal else x2 < x3
            symbol_index = -1
            if horizontal:
                if low_to_high_1 and low_to_high_2:
                    symbol_index = 3
                elif low_to_high_1 and not low_to_high_2:
                    symbol_index = 5
                elif not low_to_high_1 and low_to_high_2:
                    symbol_index = 2
                else:
                    symbol_index = 4
            elif low_to_high_1 and low_to_high_2:
                symbol_index = 4
            elif low_to_high_1 and not low_to_high_2:
                symbol_index = 5
            elif not low_to_high_1 and low_to_high_2:
                symbol_index = 2
            else:
                symbol_index = 3
            self.draw_character(x2, y2, symbols[symbol_index], color)

    def set_prompt(
        self,
        text: str,
        annotations: list[str] | None = None,
        annotation_colors: list[Color] | None = None,
    ) -> None:
        """Sets the prompt text and annotations for the terminal.

        The prompt text will be displayed at the bottom of the terminal, just before the user input.
        Annotations will be displayed below the prompt.

        Args:
            text (str): The prompt text.
            annotations (list[str] | None, optional): The annotations for the prompt. Defaults to None.
            annotation_colors (list[Color] | None, optional): The colors for the annotations. Defaults to None.
        """
        if annotations is None:
            annotations = []
        self.prompt = text
        self.draw_text(1, self.height + 1, text + (self.width - len(text) - 1) * " ")
        annotations = [x + (self.width - len(x) - 1) * " " for x in annotations]
        annotations += [" " * (self.width - 1)] * (PROMPT_HEIGHT - 2 - len(annotations))
        if annotation_colors is not None:
            annotation_colors += [Color.white] * (PROMPT_HEIGHT - 2 - len(annotation_colors))

        for i, annotation in enumerate(annotations):
            self.draw_text(
                1,
                self.height + 2 + i,
                annotation,
                color=annotation_colors[i] if annotation_colors is not None else Color.white,
            )

    def print_debug(self, text: str) -> None:
        """Prints debug information to the terminal.

        Debug information is displayed at the bottom of the terminal, just below the prompt.

        Args:
            text (str): The debug information to be printed.
        """
        text = text.replace("\n", "\\n")
        text += (self.width - len(text)) * " "
        debug_rows = ["".join(x) for x in self.character_buffer[self.height + PROMPT_HEIGHT : self.__full_height()]]
        for i in range(self.debug_height - 1, 0, -1):
            debug_rows[i] = debug_rows[i - 1]
        debug_rows[0] = text
        for i, row in enumerate(debug_rows):
            self.draw_text(0, self.height + PROMPT_HEIGHT + i, row)

    def update(self) -> None:
        """Updates the terminal display.

        All drawing/printing operations above are written to an intermediate buffer.
        Only after calling this method, the buffer is flushed to the terminal.
        """
        _move_cursor(0, 0)
        print(self.color_buffer[0][0].value, end="")
        current_color = self.color_buffer[0][0]
        for y, row in enumerate(self.character_buffer):
            for x, symbol in enumerate(row):
                if current_color != self.color_buffer[y][x]:
                    print(self.color_buffer[y][x].value, end="")
                    current_color = self.color_buffer[y][x]
                print(symbol, end="")
            print("\n", end="", flush=False)
        _move_cursor(len(self.prompt) + 2, self.height + 2)


def _clear_screen() -> None:
    r"""Clears the terminal screen by printing the escape sequence "\033[2J"."""
    print("\033[2J", end="", flush=True)


def _move_cursor(x: int, y: int) -> None:
    r"""Moves the terminal cursor to the specified position using the escape sequence "\033[y;xH".

    Args:
        x (int): The x-coordinate of the cursor position.
        y (int): The y-coordinate of the cursor position.
    """
    print(f"\033[{y};{x}H", end="", flush=True)
