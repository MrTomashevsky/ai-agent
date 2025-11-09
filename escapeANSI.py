# This Python file uses the following encoding: utf-8
from enum import Enum


# ANSI escape sequence colors for foreground (text)
class ColorForeground(Enum):
    BLACK = 30  # Черный цвет текста
    RED = 31  # Красный цвет текста
    GREEN = 32  # Зеленый цвет текста
    YELLOW = 33  # Желтый цвет текста
    BLUE = 34  # Синий цвет текста
    MAGENTA = 35  # Пурпурный цвет текста
    CYAN = 36  # Голубой цвет текста
    WHITE = 37  # Белый цвет текста

    BRIGHT_BLACK = 90  # Яркий черный цвет текста (серый)
    BRIGHT_RED = 91  # Яркий красный цвет текста
    BRIGHT_GREEN = 92  # Яркий зеленый цвет текста
    BRIGHT_YELLOW = 93  # Яркий желтый цвет текста
    BRIGHT_BLUE = 94  # Яркий синий цвет текста
    BRIGHT_MAGENTA = 95  # Яркий пурпурный цвет текста
    BRIGHT_CYAN = 96  # Яркий голубой цвет текста
    BRIGHT_WHITE = 97  # Яркий белый цвет текста


# ANSI escape sequence colors for background
class ColorBackground(Enum):
    BLACK = 40  # Черный цвет фона
    RED = 41  # Красный цвет фона
    GREEN = 42  # Зеленый цвет фона
    YELLOW = 43  # Желтый цвет фона
    BLUE = 44  # Синий цвет фона
    MAGENTA = 45  # Пурпурный цвет фона
    CYAN = 46  # Голубой цвет фона
    WHITE = 47  # Белый цвет фона

    BRIGHT_BLACK = 100  # Яркий черный цвет фона (серый)
    BRIGHT_RED = 101  # Яркий красный цвет фона
    BRIGHT_GREEN = 102  # Яркий зеленый цвет фона
    BRIGHT_YELLOW = 103  # Яркий желтый цвет фона
    BRIGHT_BLUE = 104  # Яркий синий цвет фона
    BRIGHT_MAGENTA = 105  # Яркий пурпурный цвет фона
    BRIGHT_CYAN = 106  # Яркий голубой цвет фона
    BRIGHT_WHITE = 107  # Яркий белый цвет фона

    # ANSI escape sequence text styles


class Style(Enum):
    BOLD = 1  # Жирный шрифт
    DIM = 2  # Тусклый/бледный шрифт
    ITALIC = 3  # Курсив
    UNDERLINE = 4  # Подчеркнутый текст
    BLINK = 5  # Мигающий текст
    REVERSE = 7  # Инвертированные цвета (текст и фон)
    HIDDEN = 8  # Скрытый текст (невидимый)
    STRIKETHROUGH = 9  # Зачеркнутый текст


# ANSI escape sequence reset codes


class Reset(Enum):

    ALL = 0  # Сброс всех атрибутов (цветов и стилей)
    BOLD = 21  # Сброс жирного шрифта
    DIM = 22  # Сброс тусклого шрифта
    ITALIC = 23  # Сброс курсива
    UNDERLINE = 24  # Сброс подчеркивания
    BLINK = 25  # Сброс мигания
    REVERSE = 27  # Сброс инверсии цветов
    HIDDEN = 28  # Сброс скрытого текста
    STRIKETHROUGH = 29  # Сброс зачеркивания


# Добавляет escape-последовательности цвета и стиля к тексту
def colorText(
    text: str,
    foreground: ColorForeground = None,
    background: ColorBackground = None,
    style: Style = None,
) -> str:
    codes = []

    if style:
        codes.append(style.value)
    if foreground:
        codes.append(foreground.value)
    if background:
        codes.append(background.value)

    if not codes:
        return text

    escape_sequence = "\033[" + ";".join(map(str, codes)) + "m"
    return f"{escape_sequence}{text}\033[{Reset.ALL.value}m"


# Создает функцию для окрашивания текста с заданными параметрами
def createColorFunction(
    foreground: ColorForeground = None,
    background: ColorBackground = None,
    style: Style = None,
):
    return lambda text: colorText(text, foreground, background, style)


black = createColorFunction(foreground=ColorForeground.BLACK)
red = createColorFunction(foreground=ColorForeground.RED)
green = createColorFunction(foreground=ColorForeground.GREEN)
yellow = createColorFunction(foreground=ColorForeground.YELLOW)
blue = createColorFunction(foreground=ColorForeground.BLUE)
magenta = createColorFunction(foreground=ColorForeground.MAGENTA)
cyan = createColorFunction(foreground=ColorForeground.CYAN)
white = createColorFunction(foreground=ColorForeground.WHITE)

brightBlack = createColorFunction(foreground=ColorForeground.BRIGHT_BLACK)
brightRed = createColorFunction(foreground=ColorForeground.BRIGHT_RED)
brightGreen = createColorFunction(foreground=ColorForeground.BRIGHT_GREEN)
brightYellow = createColorFunction(foreground=ColorForeground.BRIGHT_YELLOW)
brightBlue = createColorFunction(foreground=ColorForeground.BRIGHT_BLUE)
brightMagenta = createColorFunction(foreground=ColorForeground.BRIGHT_MAGENTA)
brightCyan = createColorFunction(foreground=ColorForeground.BRIGHT_CYAN)
brightWhite = createColorFunction(foreground=ColorForeground.BRIGHT_WHITE)

bold = createColorFunction(style=Style.BOLD)
dim = createColorFunction(style=Style.DIM)
italic = createColorFunction(style=Style.ITALIC)
underline = createColorFunction(style=Style.UNDERLINE)
blink = createColorFunction(style=Style.BLINK)
reverse = createColorFunction(style=Style.REVERSE)
hidden = createColorFunction(style=Style.HIDDEN)
strikethrough = createColorFunction(style=Style.STRIKETHROUGH)

# Пример использования
if __name__ == "__main__":
    print(red("Этот текст красный"))
    print(green("Этот текст зеленый"))
    print(blue("Этот текст синий"))
    print(brightRed("Этот текст ярко-красный"))

    # Использование напрямую через enum
    print(colorText("Этот текст желтый", foreground=ColorForeground.YELLOW))
    print(colorText("Этот текст на красном фоне", background=ColorBackground.RED))

    # Комбинирование цветов и стилей
    print(
        colorText(
            "Жирный красный текст", foreground=ColorForeground.RED, style=Style.BOLD
        )
    )
    print(
        colorText(
            "Подчеркнутый синий на желтом фоне",
            foreground=ColorForeground.BLUE,
            background=ColorBackground.YELLOW,
            style=Style.UNDERLINE,
        )
    )

    # Демонстрация всех цветов переднего плана
    foregroundColors = [
        (ColorForeground.BLACK, "Черный"),
        (ColorForeground.RED, "Красный"),
        (ColorForeground.GREEN, "Зеленый"),
        (ColorForeground.YELLOW, "Желтый"),
        (ColorForeground.BLUE, "Синий"),
        (ColorForeground.MAGENTA, "Пурпурный"),
        (ColorForeground.CYAN, "Голубой"),
        (ColorForeground.WHITE, "Белый"),
    ]

    print("\nЦвета текста:")
    for color, name in foregroundColors:
        print(colorText(f"{name} текст", foreground=color))

    # Демонстрация ярких цветов
    brightColors = [
        (ColorForeground.BRIGHT_BLACK, "Яркий черный"),
        (ColorForeground.BRIGHT_RED, "Яркий красный"),
        (ColorForeground.BRIGHT_GREEN, "Яркий зеленый"),
        (ColorForeground.BRIGHT_YELLOW, "Яркий желтый"),
        (ColorForeground.BRIGHT_BLUE, "Яркий синий"),
        (ColorForeground.BRIGHT_MAGENTA, "Яркий пурпурный"),
        (ColorForeground.BRIGHT_CYAN, "Яркий голубой"),
        (ColorForeground.BRIGHT_WHITE, "Яркий белый"),
    ]

    print("\nЯркие цвета текста:")
    for color, name in brightColors:
        print(colorText(f"{name} текст", foreground=color))
