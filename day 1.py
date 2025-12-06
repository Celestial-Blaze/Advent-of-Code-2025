# need to find password
# 0 - 99 numbers on dial
# left right distance for rotation
# circularly linked list would be perfect
# dial starts at 50
# decoy: The actual password is the number of times the dial is left pointing at 0 after any rotation in the sequence
# okay so multiple rotations
# mod doesn't work, need to use division
# aaaaaaaaaaaaaaaaaaaaaaaaaa why math

current_pointer = 50
zero_counter = 0
data = open("day1_input.txt", "r").readlines()

for rotation in data:
    rotation = rotation.strip()
    direction = rotation[0]
    clicks = int(rotation[1:])

    if direction == "R":
        previous_pointer = current_pointer
        zero_crossings = abs(previous_pointer + clicks) // 100
        zero_counter += zero_crossings
        # if previous_pointer == 0:
        #     zero_counter -= 1
        current_pointer = (current_pointer + clicks) % 100
        if current_pointer > 99:
            zero_counter += 1
            print("right crossing happened\n")
        if current_pointer == 0:
            zero_counter += 1
            print("at zero\n")
        print(previous_pointer, clicks, current_pointer, zero_crossings)

    elif direction == "L":
        previous_pointer = current_pointer
        zero_crossings = abs(previous_pointer - clicks) // 100
        zero_counter += zero_crossings
        # if previous_pointer == 0:
        #     zero_counter -= 1
        current_pointer = (current_pointer - clicks) % 100
        if current_pointer < 0:
            zero_counter += 1
            print("left crossing happened\n")
        if current_pointer == 0:
            zero_counter += 1
            print("at zero\n")
        print(previous_pointer, -1 * clicks, current_pointer, zero_crossings)

print(zero_counter)
