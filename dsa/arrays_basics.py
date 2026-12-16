def find_element(arr: list[int], target: int) -> int:
    """Return the index of target in arr, or -1 if not found."""
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1


def find_max(arr: list[int]) -> int:
    """Return the largest element in a non-empty list."""
    if not arr:
        raise ValueError("Array cannot be empty")
    max_val = arr[0]
    for num in arr[1:]:
        max_val = max(max_val, num)
    return max_val


def main() -> None:
    numbers = [10, 25, 40, 55, 70]
    target = 40
    result_index = find_element(numbers, target)
    if result_index != -1:
        print(f"Found {target} at index {result_index}.")
    else:
        print(f"{target} not found in the array.")


if __name__ == "__main__":
    main()