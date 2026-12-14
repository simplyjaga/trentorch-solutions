def count_comparisons_linear_search(arr, target):
    """
    arr:    a list of numbers
    target: the value being searched for

    Returns:
        (found, comparisons): found is True if target is in arr, False
        otherwise. comparisons is the number of element-to-target
        comparisons actually performed (stop as soon as a match is
        found -- don't keep scanning).
    """
    # TODO: Implement a left-to-right linear scan, counting comparisons.
    found, comparisons = False, 0
    for n in arr:
        comparisons += 1
        if target == n:
            found = True
            break
    return found, comparisons


def count_comparisons_binary_search(sorted_arr, target):
    """
    sorted_arr: a list of numbers, already sorted ascending
    target:     the value being searched for

    Returns:
        (found, comparisons): same shape as count_comparisons_linear_search,
        but using binary search -- each comparison must actually halve
        the remaining search space.
    """
    # TODO: Implement binary search from Theory, counting one
    # comparison per midpoint check.
    found, comparisons = False, 0
    start, end = 0, len(sorted_arr)-1
    while start <= end:
        comparisons += 1
        mid = (start + end) // 2
        if sorted_arr[mid] == target:
            found = True
            break
        elif sorted_arr[mid] > target:
            end = mid - 1
        else:
            start = mid + 1

    return found, comparisons
