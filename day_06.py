with open('input/day_06.txt.txt','r') as file_object:
    input_text = file_object.read()
    instructions = file_object.read().strip()

grid = [[0 for _ in range(1000)] for _ in range(1000)]

for line in instructions:
    line = line.strip()
    cmd = ''
    coords_str = ''

    if line.startswith('turn on'):
        cmd = 'on'
        coords_str = line[8:]
    elif line.startswith('turn off'):
        cmd = 'off'
        coords_str = line[9:]
    elif line.startswith('toggle'):
        cmd = 'toggle'
        coords_str = line[7:]

    coords = coords_str.split(' through ')
    start_x, start_y = map(int, coords[0].split(','))
    end_x, end_y = map(int, coords[1].split(','))

    for x in range(start_x, end_x + 1):
        for y in range(start_y, end_y + 1):
            if cmd == 'on':
                grid[x][y] = 1
            elif cmd == 'off':
                grid[x][y] = 0
            elif cmd == 'toggle':
                grid[x][y] = 1 - grid[x][y]

total_lit = sum(sum(row) for row in grid)
print(total_lit)