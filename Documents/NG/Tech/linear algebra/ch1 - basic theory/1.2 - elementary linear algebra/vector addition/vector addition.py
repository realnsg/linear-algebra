print('adding 2 dimensional vectors, format as "(x, y)"')
while True:
    while True:
        try:
            raw1 = input("vector 1: ")
            cleaned1 = raw1.strip("() ")
            parts1 = cleaned1.split(",")
            x1, y1 = float(parts1[0].strip()), float(parts1[1].strip())
            break
        except ValueError:
            print("use numbers only")

    while True:
        try:
            raw2 = input("vector 2: ")
            cleaned2 = raw2.strip("() ")
            parts2 = cleaned2.split(",")
            x2, y2 = float(parts2[0].strip()), float(parts2[1].strip())
            break
        except ValueError:
            print("use numbers only")

    print(f'the sum of the vectors is ({round(x1+x2, 4)}, {round(y1+y2, 4)})')