import sys

lines = list()
file = open("input.txt", "r")
for each in file:
    lines.append(each)

commands = lines[0]
distance = 0

current_offset = 0 # r = 0, o = 1, y = 2, g = 3, b = 4, v = 5
next = -1

# Part I doesn't rearrange the commands

cnt_r = commands.count('r')
cnt_o = commands.count('o')
cnt_y = commands.count('y')
cnt_g = commands.count('g')
cnt_b = commands.count('b')
cnt_v = commands.count('v')

new_cmds = ''

for _ in range(cnt_r):
    new_cmds += 'r'
for _ in range(cnt_v):
    new_cmds += 'v'
for _ in range(cnt_b):
    new_cmds += 'b'
for _ in range(cnt_g):
    new_cmds += 'g'
for _ in range(cnt_y):
    new_cmds += 'y'
for _ in range(cnt_o):
    new_cmds += 'o'

commands = new_cmds

for ch in commands:
    match ch:
        case 'r':
            next = 0
        case 'o':
            next = 1
        case 'y':
            next = 2
        case 'g':
            next = 3
        case 'b':
            next = 4
        case 'v':
            next = 5
        case _:
            print('Program terminated')
            print(distance)
            print(ch)
            sys.exit()

    added = (6 - (current_offset - next) % 6)
    if added == 0:
        added = 6
    distance += added
    
    print(ch + ' ' + str(distance))
    current_offset = next


            
print(distance)
