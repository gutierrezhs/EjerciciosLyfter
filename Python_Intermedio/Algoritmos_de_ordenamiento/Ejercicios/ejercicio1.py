def bubble_sort(list):
    for index_out in range(0, len(list)):
        for index in range(0, len(list) - 1 - index_out):
            current_value = list[index]
            next_value = list[index + 1]

            if current_value > next_value:
                list[index] = next_value
                list[index + 1] = current_value
                
    return list
try:
    list1= [8,9,6,4,5,3,7,6,2,1]
    if not list1:
        raise ValueError("List empty")
    else:
        print(f"Initial list: {list1}")
    print(f"Ordered list: {bubble_sort(list1)}")
except ValueError as ex:
    print(ex)