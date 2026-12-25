def bubble_add(a, x):
    a.append(x)
    i = len(a) - 1
    while i > 0 and a[i] < a[i - 1]:
        a[i], a[i - 1] = a[i - 1], a[i]
        i -= 1
    return a

massiv = [2, 5, 8, 12, 20]
print(bubble_add(massiv, 7))

