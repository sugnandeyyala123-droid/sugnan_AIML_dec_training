
marks_list = [58, 76, 45, 32, 89]
marks_tuple = tuple(marks_list)

print(marks_list, "type", type(marks_list))
print(marks_tuple, "type", type(marks_tuple))

print("highest marks:", max(marks_list))
print("lowest marks:", min(marks_list))

count = 0
if marks_list[0] >= 40:
    count += 1
if marks_list[1] >= 40:
    count += 1
if marks_list[2] >= 40:
    count += 1
if marks_list[3] >= 40:
    count += 1
if marks_list[4] >= 40:
    count += 1
print("marks above 40:", count)

valid = ((0<marks_list[0]<100) and (0<marks_list[1]<100) and (0<marks_list[2]<100) and (0<marks_list[3]<100) and (0<marks_list[4]<100))
print("All marks valid (0 to 100):", valid)

# trying to change one element in a list and a tuple
marks_list[0] = 43
marks_tuple[0] = 43
print(marks_list)
print(marks_tuple)
# observation: the first line will work, but the second line throws an error because tuples are immutable.
