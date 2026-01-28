with open('input/day_01.txt.txt','r') as file_object:
    input_text = file_object.read()
    instructions = file_object.read().strip()

floor = 0
for char in instructions:
    if char == '(':
        floor += 1
    elif char == ')':
        floor -= 1

print(floor)
