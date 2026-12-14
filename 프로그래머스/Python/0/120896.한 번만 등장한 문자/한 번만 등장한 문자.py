def solution(s):
    answer = []
    counts = {}
    
    for char in s:
        counts[char] = counts.get(char, 0) + 1
    
    #리스트 컴프리헨션 
    #answer = [k for k, v in counts.items() if v == 1]
    for k, v in counts.items():
        if v == 1:
            answer.append(k)
    
    return "".join(sorted(answer))