s = input()
t = input()

x1, y1 = ord(s[0]), int(s[1])
x2, y2 = ord(t[0]), int(t[1])

moves = []

while x1 != x2 or y1 != y2:
    step = ""
    
    if x1 < x2:
        step += "R"
        x1 += 1
    elif x1 > x2:
        step += "L"
        x1 -= 1
    
    if y1 < y2:
        step += "U"
        y1 += 1
    elif y1 > y2:
        step += "D"
        y1 -= 1 
        
    moves.append(step)
    
print(len(moves))

for m in moves:
    print(m)