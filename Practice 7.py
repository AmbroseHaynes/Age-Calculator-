# practice7.py
# Fun with Statistics Part II
# Example run:
# Enter a number: 10
# Do you want to enter another number? (y/n): y
# Enter a number: 5
# Do you want to enter another number? (y/n): y
# Enter a number: 20
# Do you want to enter another number? (y/n): n
# Sum: 35
# Avg: 11.67
# Min: 5
# Max: 20
# Count: 3

def get_nums():
    """
    Prompt user for integers until they choose to stop.
    Returns: list of integers
    """
    nums = []
    while True:
        # input validation for integer
        while True:
            try:
                n = int(input("Enter a number: "))
                break
            except ValueError:
                print("Invalid input. Please enter a whole number.")

        nums.append(n)

        # input validation for y/n
        while True:
            cont = input("Do you want to enter another number? (y/n): ").lower()
            if cont in ['y', 'n']:
                break
            else:
                print("Invalid input. Please enter 'y' or 'n'.")
        if cont == 'n':
            break
    return nums


def calc_sum(nums):
    """Return the sum of the list."""
    total = 0
    for n in nums:
        total += n
    return total


def calc_avg(nums):
    """Return the average of the list."""
    total = calc_sum(nums)
    count = len(nums)
    avg = total / count
    return avg


def calc_min(nums):
    """Return the minimum value in the list."""
    smallest = nums[0]
    for n in nums:
        if n < smallest:
            smallest = n
    return smallest


def calc_max(nums):
    """Return the maximum value in the list."""
    largest = nums[0]
    for n in nums:
        if n > largest:
            largest = n
    return largest


def main():
    nums = get_nums()
    if nums:
        print("Sum:", calc_sum(nums))
        print("Avg:", round(calc_avg(nums), 2))
        print("Min:", calc_min(nums))
        print("Max:", calc_max(nums))
        print("Count:", len(nums))
    else:
        print("No numbers entered")


if __name__ == "__main__":
    main()
