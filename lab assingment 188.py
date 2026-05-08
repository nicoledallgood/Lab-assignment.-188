a = [1, 2, 4, 2, 5, 2, 6]
b = []

for x in a:
    if x == 2:
        continue
    b.append(x)

print(b)

nums = [9, 2, 11, 7, 11, 3]

largest = 0

for x in nums:
    if x > largest:
        largest = x

second = 0

for x in nums:
    if x > second and x != largest:
        second = x

print(second)

a = [10, 20, 30, 40, 50]

first = a[0]

for i in range(4):
    a[i] = a[i + 1]

a[4] = first

print(a)

a = [1, 2, 3, 4, 5]

k = int(input("Index do: "))

for i in range(len(a)-1, k-1, -1):
    a[i] = a[i-1]

a[k] = 99

print(a)

a = [5, 6, 7, 8, 9, 10]

k = int(input("Index do: "))

a[k] = 0

print(a)

ine = input("Sentence likho: ")

words = line.split()

big = ""

for x in words:
    if len(x) > len(big):
        big = x

print(big)
print(len(big))

s = input("Likho: ")

words = s.split()

for x in words:
    print(x, end=" | ")

a = [3, 3, 2, 3, 1, 2, 4, 4]
u = []

for num in a:
    if num not in u:
        u.append(num)

print(u)

a = [1, 1, 1, 2, 2, 3, 4, 4]

for x in set(a):  
    print(x, "->", a.count(x))

a = [8, 3, 5, 2, 9, 1]

a.sort()

print(a) 