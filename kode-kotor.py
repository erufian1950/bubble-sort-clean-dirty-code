def bs(a):
    x = 0
    y = 0
    t = 0

    for i in range(len(a)):
        for j in range(len(a)-1):
            if a[j] > a[j+1]:
                t = a[j]
                a[j] = a[j+1]
                a[j+1] = t

    for k in range(len(a)):
        print(a[k])

d = [5, 3, 8, 4, 2]

bs(d)