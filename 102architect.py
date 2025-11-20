import sys 
import math

def usage():
    with open('usage.txt', 'r') as f:
        print(f.read())
    exit(0)

def reflection():
    try:
        x = int(sys.argv[1])
        y = int(sys.argv[2])
        i = int(sys.argv[4])
    except:
        exit(84)
    a = math.cos(2*math.radians(i)) * x
    b = -math.cos(2*math.radians(i)) * y
    print("Reflection over an axis with an inclination angle of ", end ="")
    print(i, end ="")
    print(" degree")
    tab = [[math.cos(2*math.radians(i)), (math.sin(2*math.radians(i))), 0], [math.sin(2*math.radians(i)), -math.cos(2*math.radians(i)), 0], [0, 0, 1]]
    for i in range(3):
        for m in range(3):
            print("%.2f" % float(tab[i][m]), end="  ")
        print()
    print("(", end ="")
    print("%.2f" % float(x), end =", ")
    print("%.2f" % float(y), end =") => (")
    print("%.2f" % float(a), end =", ")
    print("%.2f" % float(b), end =")")
    print()
    exit(0)

def rotation():
    try:
        x = int(sys.argv[1])
        y = int(sys.argv[2])
        i = int(sys.argv[4])
    except:
        exit(84)
    a = math.cos(math.radians(i)) * y
    b = math.sin(math.radians(i)) * x
    print("Rotation by a ", end ="")
    print(i, end ="")
    print(" degree angle")
    tab = [[math.cos(math.radians(i)), -(math.sin(math.radians(i))), 0], [math.sin(math.radians(i)), math.cos(math.radians(i)), 0], [0, 0, 1]]
    for i in range(3):
        for m in range(3):
            print("%.2f" % float(tab[i][m]), end="  ")
        print()
    print("(", end ="")
    print("%.2f" % float(x), end =", ")
    print("%.2f" % float(y), end =") => (")
    print("%.2f" % float(a), end =", ")
    print("%.2f" % float(b), end =")")
    print()
    exit(0)

def scaling():
    try:
        x = int(sys.argv[1])
        y = int(sys.argv[2])
        i = int(sys.argv[4])
        j = int(sys.argv[5])
    except:
        exit(84)
    a = x * i
    b = y * j
    print("Scaling by factors ", end ="")
    print(i, end ="")
    print(" and", j)
    tab = [[i, 0, 0], [0, j, 0], [0, 0, 1]]
    for i in range(3):
        for m in range(3):
            print("%.2f" % float(tab[i][m]), end="  ")
        print()
    print("(", end ="")
    print("%.2f" % float(x), end =", ")
    print("%.2f" % float(y), end =") => (")
    print("%.2f" % float(a), end =", ")
    print("%.2f" % float(b), end =")")
    print()
    exit(0)

def translation():
    try:
        x = int(sys.argv[1])
        y = int(sys.argv[2])
        i = int(sys.argv[4])
        j = int(sys.argv[5])
    except:
        exit(84)
    a = x + i
    b = y + j
    print("Translation along vector (", end = "")
    print(i, end ="")
    print(",", j, end ="")
    print(")")
    tab = [[1, 0, i], [0, 1, j], [0, 0, 1]]
    for i in range(3):
        for m in range(3):
            print("%.2f" % float(tab[i][m]), end="  ")
        print()
    print("(", end ="")
    print("%.2f" % float(x), end =", ")
    print("%.2f" % float(y), end =") => (")
    print("%.2f" % float(a), end =", ")
    print("%.2f" % float(b), end =")")
    print()
    exit(0)

if len(sys.argv) == 2 and sys.argv[1] == "-h":
    usage()
if len(sys.argv) == 6:
    if sys.argv[3] == "-t":
        translation()
    if sys.argv[3] == "-z":
        scaling()
if len(sys.argv) == 5:
    if sys.argv[3] == "-r":
        rotation()
    if sys.argv[3] == "-s":
        reflection()
exit(84)