# 1. Area of a Circle
radius = input("Enter the radius: ")
radius = float(radius)
area = 3.14 * radius * radius
print("The area is:", area)

# 2. Expression Solver (a - b) + (a * b)
a = input("Enter a: ")
b = input("Enter b: ")

a = int(a)
b = int(b)

answer = (a - b) + (a * b)
print("The answer is:", answer)

# 3. ASCII Art Picker
choice = input("Choose art 1 or 2: ")

if choice == "1":
    print(" (\\_/) ")
    print(" ( •_•) ")
    print(" / >🍪 ")
elif choice == "2":
    print(" ★★★ ")
    print(" ★ STAR ★ ")
    print(" ★★★ ")
else:
    print("Not a valid choice.")
