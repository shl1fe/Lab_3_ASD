def binary_search_barrier(arr: list, target) -> list:
    steps = 0
    if not arr:
        return [-1, 0, -1]

    n = len(arr)
    barrier_arr = arr + [target]

    left, right = 0, n

    while left < right:
        steps += 1
        mid = (left + right) // 2

        if target.compare_keys(barrier_arr[mid]):
            right = mid
        else:
            left = mid + 1

    # проверяем left или left-1
    if left < n and not target.compare_keys(arr[left]) and not arr[left].compare_keys(target):
        return [left, steps, arr[left].other_data]

    if left > 0 and not target.compare_keys(arr[left - 1]) and not arr[left - 1].compare_keys(target):
        return [left - 1, steps, arr[left - 1].other_data]

    return [-1, steps, -1]

def binary_search_table(arr: list, target) -> list:
    steps = 0
    if not arr:
        return [-1, 0, -1]

    n = len(arr)

    step_table = []
    step = n
    while step > 0:
        step_table.append(step)
        step //= 2

    i = 0
    idx = step_table[0] - 1 if step_table else 0

    while i < len(step_table):
        steps += 1

        if idx >= n:
            idx -= step_table[i]
        elif idx < 0:
            idx += step_table[i]
        else:
            if not target.compare_keys(arr[idx]) and not arr[idx].compare_keys(target):
                return [idx, steps, arr[idx].other_data]
            elif target.compare_keys(arr[idx]):
                idx -= step_table[i]
            else:
                idx += step_table[i]

        i += 1

    if 0 <= idx < n and not target.compare_keys(arr[idx]) and not arr[idx].compare_keys(target):
        return [idx, steps, arr[idx].other_data]
    return [-1, steps, -1]