# k번쨰 던지는 사람: 2*(k-1)
# 원형 형태 -> 배열 길이를 넘어가면 % len(numbers)로 처음 위치로 돌아오게

def solution(numbers, k):
    idx = 0
    
    for _ in range(k - 1):
        idx = (idx + 2) % len(numbers)
    
    return numbers[idx]