print("welcome to verify distributive law")
while True:
    # ask user for vector 1
    while True:
        try:
            vector1 = input("enter vector 1: ")
            clean1 = vector1.strip("() ")
            parts1 = clean1.split(",")
            x1, y1 = float(parts1[0].strip()), float(parts1[1].strip())
            break
        except ValueError:
            print('please enter a vector in the format "(3, 2)"')

    # ask user for vector 2
    while True:
        try:
            vector2 = input("enter vector 2: ")
            clean2 = vector2.strip("() ")
            parts2 = clean2.split(",")
            x2, y2 = float(parts2[0].strip()), float(parts2[1].strip())
            break
        except ValueError:
            print('please enter a vector in the format "(3, 2)"')

    # ask user for scalar
    while True:
        try:
            scalar = float(input("enter your scalar: ").strip())
            break
        except ValueError:
            print('please enter a single number')

    # space it out
    print()

    # calculate left side of distributive law
    print('left side = a(x + y)')
    print(f'{scalar}(({x1}, {y1}) + ({x2}, {y2}))')
    print(f'{scalar}({x1+x2}, {y1+y2})')
    print(f'({scalar*(x1+x2)}, {scalar*(y1+y2)})')
    ls = [scalar*(x1+x2), scalar*(y1+y2)]

    # space it out
    print()

    # calculate right side of distributive law
    print('right side = ax + ay')
    print(f'{scalar}({x1}, {y1}) + {scalar}({x2}, {y2})')
    print(f'({scalar*x1}, {scalar*y1}) + ({scalar*x2}, {scalar*y2})')
    print(f'({(scalar*x1)+(scalar*x2)}, {(scalar*y1)+(scalar*y2)})')
    rs = [(scalar*x1)+(scalar*x2), (scalar*y1)+(scalar*y2)]

    equal = ls == rs
    # space it out
    print()

    if equal:
        print("they match!")
    elif equal == False:
        print("they don't match :(")

    # space it out
    print()