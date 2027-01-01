#!/usr/bin/python3
def new_in_list(my_list, idx, element):
    if idx < 0:
        return copy(my_list)
    elif idx >= len(my_list):
        return copy(my_list)
    else:
        my_list[idx] = element
        return my_list
        return new_list
