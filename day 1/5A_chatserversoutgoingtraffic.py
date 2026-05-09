import sys

users = 0 
traffic = 0
l = 0

for line in sys.stdin:
    if line.startswith("+"):
        users += 1
    elif line.startswith("-"):
        users -= 1
    else:
        msg_sti = line.find(":")
        if msg_sti != -1:
            l = (len(line) - (msg_sti + 1)) - 1 
            traffic += l * users

print(traffic)