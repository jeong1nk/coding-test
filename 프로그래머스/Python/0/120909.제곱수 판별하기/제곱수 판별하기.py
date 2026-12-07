def solution(n):
    answer = 0
    num = 1
    cnt = 1
    while num <= n:
        if cnt * cnt == n:
            return 1
        cnt += 1
        num = cnt * cnt
        
    return 2