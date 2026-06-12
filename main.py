def swap_elements(list_strs):
    temp_var = list_strs[0]
    list_strs[0] = list_strs[-1]
    list_strs[-1] = temp_var


list_str = ["one", "two", "three", "four", "five"]
swap_elements(list_str)
print(list_str)
