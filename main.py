# 16. Listdagi juft sonlar
lst = list(map(int, input().split()))
print([x for x in lst if x % 2 == 0])

# 17. Sonlar o‘rtachasi
lst = list(map(int, input().split()))
print(sum(lst)/len(lst))

# 18. Dictionary yaratish
keys = input().split()
values = input().split()
print(dict(zip(keys, values)))

# 19. Belgilar soni
s = input()
print(len(s))

# 20. So‘zlarni tartiblash
words = input().split()
print(sorted(words))
