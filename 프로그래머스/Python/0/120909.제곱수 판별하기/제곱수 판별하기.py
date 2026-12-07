def solution(n):
    num = 1
    
    while num * num <= n:
        if num * num == n:
            return 1
        num += 1

    return 2