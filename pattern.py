# Simple Triangle Pattern
symbol = input("Enter symbol: ")
rows = int(input("Enter number of rows: "))

print("\nSimple Triangle Pattern:\n")
for i in range(1, rows + 1):
    print((symbol + " ") * i)


# Full Pyramid Pattern
print("\nFull Pyramid Pattern:\n")
for i in range(1, rows + 1):
    print(" " * (rows - i) + (symbol + " ") * i)