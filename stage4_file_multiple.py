with open('c:\\Users\\hp\\Documents\\weather_modeling\\input.txt', 'r') as f:
    for line in f:
        a, b, c = map(float, line.strip().split())
        d = b**2 - 4*a*c
        print(f"\nEquation: {a}x^2 + {b}x + {c} = 0")
        if d >= 0:
            r1 = (-b + d**0.5)/(2*a)
            r2 = (-b - d**0.5)/(2*a)
            print("Roots:", r1, r2)
        else:
            print("Complex roots")

