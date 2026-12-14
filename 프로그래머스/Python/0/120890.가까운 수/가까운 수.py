def solution(array, n):
    answer = array[0]
    min_diff = abs(array[0] - n)

    for num in array[1:]:
        diff = abs(num - n)
        if diff < min_diff or (diff == min_diff and num < answer):
            min_diff = diff
            answer = num

    return answer