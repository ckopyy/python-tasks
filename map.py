items = ["1", "2", "three", "4"]

def to_num(x):
    try:
        return int(x)
    except ValueError:
        return None

nums_only = list(filter(lambda x: x is not None, map(to_num, items)))
print(nums_only)

# 2
widths = [10, 20, 5]
heights = [2, 3, 4]

areas = list(map(lambda a, b: a * b, widths, heights))
print(areas)

# 3
nums = [1, 2, 3, 4]

a = list(map(lambda x: x ** 2, nums))
b = [x ** 2 for x in nums]
print(a)
print(b)

