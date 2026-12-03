#CALCULATING THE MEAN (It is the average of the list of the given numbers.)

# mean_list = [12, 34, 45, 67, 78, 45, 80, 56]

# sum_1 = sum(mean_list)
# len_1 = len(mean_list)
# mean = sum_1 // len_1

# print(f"The mean of list: {mean_list} is: {mean}")



#CALCULATING THE MEDIAN (It is the middle value of the given list of numbers)
# import math
# median_list = [34, 45, 78, 23, 45, 67, 89, 57]
# median_list.sort()
# if len(median_list)%2==0:
#     cal_1 = median_list[len(median_list)//2]
#     cal_2 = median_list[len(median_list)//2-1]
#     final_cal = (cal_1 + cal_2)//2
#     print(f"The median for {median_list} is: {final_cal}, the number of elements in the list are even")

# else:
#     final_cal = median_list[len(median_list)/2]
#     print(f"The median for {median_list} is: {final_cal}, the number of elements in the list are odd")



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

#//////////////////////////////////////////////////////////////////////////////////////////
#CALCULATING THE MEAN (It is the average of the list of the given numbers.)

mean_list = [12, 34, 45, 67, 78, 45, 80, 56]

sum_1 = sum(mean_list)
len_1 = len(mean_list)
mean = sum_1 // len_1

print(f"The mean of list: {mean_list} is: {mean}")


# CALCULATING THE MEDIAN (It is the middle value of the given list of numbers)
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
#//////////////////////////////////////////////////////////////////////////////////////////


#CALCULATING THE  MODE (It is the most occured or the frequent value in a given list)
numbers_list =[5,4,5,3,7,6,2,1,4,5,6,7,5]
frequency= {}
for nums_list in numbers_list:
    frequency.setdefault(nums_list,0)
    frequency [nums_list]  = frequency [nums_list] + 1
var_2 = max(frequency.values())
for nums_list, val_1 in frequency.items():
    if val_1 ==var_2:
        mode = nums_list
print(nums_list)



#PRACTISE
#CALCULATING THE MEAN, MODE,MEDIAN AND PASSWORD AUTHENTICATOR  OF THE LSIT OF THE NUMBERS


#THE MODE WHICH IS THE MOST FREQUENTLY OCCURRED VALUE IN A LIST:
list_3 = [2,34,4,34,5,4,5,3,2]
frequency = {} # creating the dictionary
for nums in list_3:
    frequency.setdefault(nums, 0)
    frequency[nums] = frequency [nums] + 1 #frequency[nums], the square brackets denote the key name or the key in the sense of dictionary not the
# index number unlike in lists
max_val = max(frequency.values())
for nums , val in frequency.items():
    if max_val == val:
        print(f"The Mode of the list is : {val}")
print("Great! you found the Mode")

#MEAN
list_1 = [1,5,3,5,3,4,23,3,4]
var_1 = sum(list_1)
var_2 = len(list_1)

mean_list = var_1 / var_2
print(f"Mean = {mean_list}")



#MEDIAN
list_2 = [23,34,3,4,54,45,5]
list_2.sort()
if len(list_2)%2 == 0:
    ful_1 = list_2[len(list_2)/2]
    ful_2 = list_2[len(list_2)/2-1]
    median_re= (ful_1+ful_2)//2
    print(f"The Median of even number list of elements is : {median_re}")
else:
    ful_3 = list_2[len(list_2)/2]
    print(f'The Median of odd number of list of elements is : {ful_3}')
list_3 = [2,34,4,34,5,4,5,3,34,2,34]
frequency = {} # creating the dictionary
for nums in list_3:
    frequency.setdefault(nums, 0)
    frequency[nums] = frequency [nums] + 1 #frequency[nums], the square brackets denote the key name or the key in the sense of dictionary not the
# index number unlike in lists
max_val = max(frequency.values())
for nums , val in frequency.items():
    if max_val == val:
        print(f"The Mode of the list is : {val}")
        break
print("Great! you found the Mode")




#...
list_3 = [2,34,4,34,5,4,5,3,34,2,34]
list.sort()

if len(list_3) % 2 ==0:
    formula_1 = list_3[len(list_3)/2]
    formula_2 =  list_3[len(list_3)/2-1]
    median_val = (formula_1+formula_2)/2
    print(f"the even median is : {median_val}")
else:
    formula_3 = len(list_3)/2
    print(f" The median is {formula_3}")

list_3 = [2,34,4,34,5,4,5,3,34,2,2,2,2,34]
dic ={}
for nums in list_3:
    dic.setdefault(nums,0)  #assigns the default values to the every objects of the list and stores in the empty dictionary.
    dic[nums] = dic[nums] + 1 # checks the object that is taken from the list if it is present in dictonary if present then adds 1 to its count
high_val = max(dic.values())   # finds the maximum value from he dictionary that we created and stored values in.
for nums, val in dic.items(): # checking of every object and its value to find the highest one in the dictionary.
    if high_val == val:
        print(f"The mode is the {nums}")
        break
print("Great! you found it")



