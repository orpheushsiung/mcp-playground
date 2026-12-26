import logging

logger = logging.getLogger(__name__)


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeError):
        logger.exception("讀取檔案失敗：%s", path)
        raise


def write_file(path, content):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    except (OSError, UnicodeError):
        logger.exception("寫入檔案失敗：%s", path)
        raise


def count_lines(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return sum(1 for _ in f)
    except (OSError, UnicodeError):
        logger.exception("計算行數失敗：%s", path)
        raise


def append_line(path, line):
    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except (OSError, UnicodeError):
        logger.exception("附加內容失敗：%s", path)
        raise
