print("welcome to scalar multiplication")
while True:
    while True:
        try:
            vector = input("enter your vector: ")
            cleanvector = vector.strip("() ")
            parts = cleanvector.split(",")
            x, y = float(parts[0].strip()), float(parts[1].strip())
            break
        except ValueError:
            print('please enter a vector in the format "(3, 2)"')

    while True:
        try:
            scalar = input("enter your scalar: ")
            cleanscalar = float(scalar.strip("() "))
            break
        except ValueError:
            print("please enter a number for the scalar")

    print(f'your new vector is ({round(x*cleanscalar, 4)}, {round(y*cleanscalar, 4)})')