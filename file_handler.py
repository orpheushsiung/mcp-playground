def read_file(path):
    f = open(path, "r")
    content = f.read()
    f.close()
    return content


def write_file(path, content):
    f = open(path, "w")
    f.write(content)


def count_lines(path):
    return len(open(path).readlines())


def append_line(path, line):
    f = open(path, "a")
    f.write(line + "\n")
    f.close()
