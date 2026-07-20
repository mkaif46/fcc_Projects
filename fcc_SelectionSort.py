def selection_sort(numbers):
    length = len(numbers)

    for left_position in range(length - 1):
        
        smallest_position = left_position
     
        for current_position in range(left_position + 1, length):
            if numbers[current_position] < numbers[smallest_position]:
                smallest_position = current_position

        if smallest_position != left_position:
            numbers[left_position], numbers[smallest_position] = (
                numbers[smallest_position],
                numbers[left_position]
            )

    return numbers