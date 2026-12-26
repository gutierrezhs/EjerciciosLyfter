def bubble_sort(list):
    for index_out in range(0, len(list)):
        for index in range(len(list) - 1, -1, -1):
            current_value = list[index]
            previous_value = list[index - 1]

            if current_value <  previous_value:
                if not index == 0:
                    list[index] = previous_value
                    list[index - 1] = current_value
                else:
                    continue
                
    return list
try:
    list1= [9,8,7,6,5,4,3,2,1]
    if not list1:
        raise ValueError("List empty")
    else:
        print(f"Initial list: {list1}")
    print(f"Ordered list: {bubble_sort(list1)}")
except ValueError as ex:
    print(ex)