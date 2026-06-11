def swap_elements(list_strs):
    list_strs.append(list_strs.pop(0))
    list_strs.insert(0, list_strs.pop(-2))


list_str = ["one", "two", "three", "four", "five"]
swap_elements(list_str)
print(list_str)
