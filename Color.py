class color:
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
BOLD = '\033[1m'
UNDERLINE = '\033[4m'
END = '\033[0m'
fivecolor = ("Red", "Green", "Blue", "Yellow", "Orange")
print(fivecolor)
print(color.BLUE + BOLD + "First Color:" + END, fivecolor[0])
print(color.YELLOW + BOLD + "Last Color:" + END, fivecolor[4])
print(color.RED + BOLD + "Number of Colors:" + END, len(fivecolor))