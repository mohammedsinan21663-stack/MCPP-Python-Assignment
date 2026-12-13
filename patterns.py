
# Multiplication Tables from 1 to 10

print("MULTIPLICATION TABLES FROM 1 TO 10")
print("-----------------------------------")

for i in range(1, 11):

    for j in range(1, 11):
        print(f"{i * j:4}", end="")

    print()
