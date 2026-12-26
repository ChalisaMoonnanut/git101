def bubble_sort(numbers):
    n = len(numbers)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers

if __name__ == '__main__':
    numbers = list(map(int, input("Enter integer number with space: ").split()))
    sorted_numbers = bubble_sort(numbers)
    print("Sorted number is", sorted_numbers)