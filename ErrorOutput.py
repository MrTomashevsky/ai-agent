import escapeANSI
import inspect


# создает строку с ифнормацией о файле, функции и строке, где была вызвана createStdout
def createStdout(message) -> str:
    current_frame = inspect.currentframe()
    caller_frame = current_frame.f_back.f_back
    caller_info = inspect.getframeinfo(caller_frame)
    return f"{escapeANSI.green(caller_info.filename)}::{escapeANSI.blue(caller_info.function)}:{escapeANSI.brightBlue(caller_info.lineno)}:\n\t{message}"


def printStdout(message):
    print(createStdout(message))
