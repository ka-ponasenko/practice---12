string1 = input()
string2 = input()
string3 = input()
a = set(string1)
b = set(string2)
c = set(string3)

d = (a-b-c)|(b-a-c)|(c-a-b)

print(*d)
