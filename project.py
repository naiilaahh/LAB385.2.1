# # Starting Array
# tools = ['Laptop', 'Monitor', 'Keyboard', 'Mouse']

# # Goal print laptop out of our list
# print(tools[0])

# # Grab mouse from tools
# print(tools[-1])

# # Create a subarray of monitor and keyboard from the list 
# # Remove monitor and keyboard from list and save in a new list
# # Stop index is NOT inclusive
# removed = tools[1:3]
# print(removed)

# # replaced monitor with webcam
# tools [1] = 'Webcam'
# print(tools)

# # Add desk to tools
# tools.append('Desk')

# print(tools)

# # Add headphones at first index
# tools.insert(1, 'Headphones')
# print(tools)

# # Remove Keyboard
# tools.remove('Keyboard')
# print(tools)

# # figure out how many items are in tools to variable
# numofitems = len(tools)
# print(f'Tool Length: {numofitems}')
# formatted string - is use curly brackets you can insert a dynamic expression/variable into a string



# Pass by Reference

original_list = [1, 2, 3]

new_reference = original_list

# changes one shallow copy will change the other
new_reference.append(4)

print('ref list', new_reference)
print('og list', original_list)
print(original_list == new_reference)

# Deep Copy - for when you want to manipulate data without changing source
new_deep_copy = original_list.copy()
new_deep_copy.append(13)
print('og list', original_list)
print('deep copy', new_deep_copy)


# Part 3 ---------------------------
# Lists and Functions

recent_first = [1989, 1991, 1997, 2000]
recent_last = [2022, 2018, 2016, 2011]

def reorder_years(recent_first, recent_last):
    recent_last.reverse()

    recent_first.extend(recent_last)

    return recent_first

reorder_years(recent_first,recent_last)

print(recent_first)