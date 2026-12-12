def solution(my_string):
    list_ms = set()
    answer = []
    
    for char in my_string:
        if char not in list_ms:
            list_ms.add(char)
            answer.append(char)
            
    return "".join(answer)