# Day 2 - Gift Shop
# Need to identify invalid ID numbers and add them up
# Invalid ID: has some sequence of digits twice
# Ranges are given
# Obvious solution: use regex
import re
ranges = open("day2_input.txt", "r").read()
ranges = ranges.split(",")
for i in range(len(ranges)):
    ranges[i] = ranges[i].split("-")
total = 0
for this_range in ranges:
    for value in range(int(this_range[0]), int(this_range[1])+1):
        value = str(value)
        size = len(value)
        # if size % 2 == 0:
        #     first_half = value[:size//2]
        #     second_half = value[size//2:]
        #     if first_half == second_half:
        #         total += int(value)
        flag = False  # whether matched
        for i in range(size//2, 0, -1):
            # i is the length of the pattern we're trying
            # loving the computational complexity ahahahaha
            first_half = value[:i]
            # re.fullmatch(pattern, string, flags=0)
            pattern = fr"({first_half})\1+"  # \1 is a backreference to capture exact matches to previous text only
            match = re.fullmatch(pattern, value)
            if match is not None:
                # print(f"value: {value}\n{match}")
                flag = True
        if flag:
            total += int(value)
print(total)
# success :)
