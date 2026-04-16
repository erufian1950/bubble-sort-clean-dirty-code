def bubble_sort(numbers):
    """
    Sort a list of numbers using Bubble Sort algorithm.
    """

    size = len(numbers)

    for i in range(size - 1):
        for j in range(size - i - 1):

            if numbers[j] > numbers[j + 1]:
                swap(numbers, j, j + 1)

    return numbers


def swap(array, first_index, second_index):
    """
    Swap two elements inside an array.
    """

    temp = array[first_index]
    array[first_index] = array[second_index]
    array[second_index] = temp


def print_numbers(numbers):
    """
    Print numbers in a list.
    """

    for number in numbers:
        print(number)


numbers = [5, 3, 8, 4, 2]

sorted_numbers = bubble_sort(numbers)

print_numbers(sorted_numbers)