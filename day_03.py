with open('input/day_03.txt.txt','r') as file_object:
    input_text = file_object.read()
    directions = file_object.read().strip()

current_x, current_y = 0, 0
visited_houses = {(current_x, current_y)}

for move in directions:
    if move == '^':
        current_y += 1
    elif move == 'v':
        current_y -= 1
    elif move == '>':
        current_x += 1
    elif move == '<':
        current_x -= 1

    visited_houses.add((current_x, current_y))

print(len(visited_houses))