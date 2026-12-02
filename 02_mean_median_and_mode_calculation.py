#CALCULATING THE MEAN (It is the average of the list of the given numbers.)

mean_list = [12, 34, 45, 67, 78, 45, 80, 56]

sum_1 = sum(mean_list)
len_1 = len(mean_list)
mean = sum_1 // len_1

print(f"The mean of list: {mean_list} is: {mean}")



#CALCULATING THE MEDIAN (It is the middle value of the given list of numbers)

median_list = [34, 45, 78, 23, 45, 67, 89, 57]

if len(median_list)%2==0:
    cal_1 = median_list[len(median_list)//2]
    cal_2 = median_list[len(median_list)//2-1]
    final_cal = (cal_1 + cal_2)//2
    print(f"The median is: {final_cal}")