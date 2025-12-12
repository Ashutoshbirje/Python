lst = [1.5, "Python", -5, 4, 0.8, -3.2, 'C++']
lst.append(0.8)
lst.append([4, 1.5, 6, 0.8])
lst.insert(2, "NewElement")
lst.remove('C++')
del lst[5]
index = lst.index(-5)
occurrence_of_4 = lst.count(4)
sliced_list = lst[2:7]
reversed_lst = lst[::-1]
copied_lst = lst.copy()

print("Modified List:", lst)
print("Index of 5:", index)  
print("Occurrence of 4:", occurrence_of_4)
print("Sliced List:", sliced_list)
print("Reversed List:", reversed_lst)
print("Copied List:", copied_lst)
