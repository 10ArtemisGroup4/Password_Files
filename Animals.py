class color:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'

BOLD = '\033[1m'
UNDERLINE = '\033[4m'
END = '\033[0m'

animals = "dog", "cat", "bird"
tupleanimals = tuple(animals)
listanimals = list(animals)
backtolistanimals = list(tupleanimals)
print(BOLD + color.GREEN + "List:" + END, listanimals)
print(BOLD + color.YELLOW + "Tuple:" + END, tupleanimals)
print(BOLD + color.BLUE + "Back to List:" + END, backtolistanimals)