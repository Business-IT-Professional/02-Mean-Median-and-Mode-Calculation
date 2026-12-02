#CALCULATING THE MEAN (It is the average of the list of the given numbers.)

# mean_list = [12, 34, 45, 67, 78, 45, 80, 56]

# sum_1 = sum(mean_list)
# len_1 = len(mean_list)
# mean = sum_1 // len_1

# print(f"The mean of list: {mean_list} is: {mean}")



#CALCULATING THE MEDIAN (It is the middle value of the given list of numbers)
import math
median_list = [34, 45, 78, 23, 45, 67, 89, 57]
median_list.sort()
if len(median_list)%2==0:
    cal_1 = median_list[len(median_list)//2]
    cal_2 = median_list[len(median_list)//2-1]
    final_cal = (cal_1 + cal_2)//2
    print(f"The median for {median_list} is: {final_cal}, the number of elements in the list are even")

else:
    final_cal = median_list[len(median_list)/2]
    print(f"The median for {median_list} is: {final_cal}, the number of elements in the list are odd")



#QUESTION:  Why printing 51 if it is not in the list?

#ANSWER:  When a list has an even number of items, there is no single middle number sitting in the center.
# Instead, there is an empty gap right down the middle, with two numbers sitting on either side of that gap.
# Look at your sorted list of 8 numbers split down the exact center:
# [23, 34, 45, 45] | [57, 67, 78, 89](4 numbers on the left) — GAP — (4 numbers on the right)
# Because no number is standing in that center gap, we have to build a bridge halfway between the two numbers guarding the gap (45 and 57):
# Start at 45 and walk halfway toward 57.
# The distance between 45 and 57 is 12 (57 - 45 = 12).
# Half of 12 is 6.
# 45 + 6 = 51 (which is the exact same thing as (45 + 57) / 2 = 51).
# 51 is the exact halfway point between 45 and 57. Even though 51 isn't in your list,
# it acts as the dividing line: 4 numbers in your list are smaller than 51, and 4 numbers in your list are larger than 51.
# (Note: When a list has an odd number of items—like 7 or 9—there IS a single number standing right in the center,
# so the median will always be one of the actual numbers from your list.)


#CALCULATING THE  MODE (It is the most occured or the frequent value in a given list)

