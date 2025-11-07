# 1-m
for a in range(50):
    if a % 7 == 0:
        break
    print(a)

# 2-m
for a in range(100,150):
     if a == 137:
        print(a,"parol topildi")
        break
# 3-m
sum = 0

for a in range(11):
    sum += a
    if sum >= 20:
        break
print(sum)

# 4-m
kop = 1

for a in range(1,21):
    kop *= a
    if kop >= 10000:
        break
print(kop)
