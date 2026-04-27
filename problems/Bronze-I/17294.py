k = input()

if len(set(k)) == 1:  # 모든 숫자가 같은 경우
    print('◝(⑅•ᴗ•⑅)◜..°♡ 뀌요미!!')
elif len(k) == 2:  # 자릿수가 2인 경우
    print('◝(⑅•ᴗ•⑅)◜..°♡ 뀌요미!!')
else:  # 자릿수가 3 이상인 경우
    d = int(k[0]) - int(k[1])
    for i in range(1, len(k)-1):  # 초기값을 변경하고 인덱스 범위 수정
        if int(k[i]) - int(k[i+1]) != d:
            print('흥칫뿡!! <(￣ ﹌ ￣)>')
            break
    else:  # for문이 정상적으로 끝난 경우
        print('◝(⑅•ᴗ•⑅)◜..°♡ 뀌요미!!')
        
        #gpt
