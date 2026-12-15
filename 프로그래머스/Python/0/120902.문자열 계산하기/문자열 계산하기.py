def solution(my_string):
    list_ms = my_string.split(" ")
    answer = int(list_ms[0])

    for idx in range(1, len(list_ms), 2):
        op = list_ms[idx]
        num = int(list_ms[idx + 1])

        if op == "+":
            answer += num
        elif op == "-":
            answer -= num

    return answer