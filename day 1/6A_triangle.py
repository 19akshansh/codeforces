sticks = sorted(list(map(int, input().split())))

def check(a, b, c):
    if a + b > c:
        return "TRIANGLE"
    elif a + b == c:
        return "SEGMENT"
    else:
        return "IMPOSSIBLE"
        
r1 = check(sticks[0], sticks[1], sticks[2])
r2 = check(sticks[1], sticks[2], sticks[3])

if r1 == "TRIANGLE" or r2 == "TRIANGLE":
    print("TRIANGLE")
elif r1 == "SEGMENT" or r2 == "SEGMENT":
    print("SEGMENT")
else:
    print("IMPOSSIBLE")
