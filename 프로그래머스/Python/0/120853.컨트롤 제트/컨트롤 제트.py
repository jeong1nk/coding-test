#"Z"가 나오면 바로 전에 더했던 숫자를 뺀다
def solution(s):
    li_s = list(s.split(" "))
    answer = 0
    
    for idx in range(len(li_s)):
        if li_s[idx] == "Z":
            answer -= int(li_s[idx-1])
        else:
            answer += int(li_s[idx])
    
    return answer