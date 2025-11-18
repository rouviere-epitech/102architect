import sys 

while True:
    try:
        if sys.argv[1] == "-h":
            print("USAGE")
            print("     ./102architect x y transfo1 arg11 [arg12] [transfo2 arg21 [arg22]] ...")
            print()
            print()
            print("DESCRIPTION")
            print("     x abscissa of the original point")
            print("     y ordinate of the original point")
            print("     transfo arg1 [arg2]")
            print("     -t i j translation along vector (i, j)")
            print("     -z m n scaling by factors m (x-axis) and n (y-axis)")
            print("     -r d rotation centered in O by a d degree angle")
            print("     -s d reflection over the axis passing through O with an inclination")
            print("         angle of d degrees")
            break
        else:
            exit(84)
    except:
        exit(84)