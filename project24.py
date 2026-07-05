list_a = ["apple", 3.14, 42, "orange", 10]
list_b = [42, "banana", 3.14, 55, "apple"]

set_a = set(list_a)
set_b = set(list_b)

result_set = set_a.symmetric_difference(set_b)

symmetric_difference_list = list(result_set)

print("Symmetric Difference:", symmetric_difference_list)
