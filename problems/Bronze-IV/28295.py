# 입력 받기
directions = [int(input()) for _ in range(10)]

# 초기의 방향은 북쪽(N)
current_direction = 'N'

# 각 지시에 따라 방향 변경하기
for direction in directions:
    if direction == 1:  # 우향우
        if current_direction == 'N':
            current_direction = 'E'
        elif current_direction == 'E':
            current_direction = 'S'
        elif current_direction == 'S':
            current_direction = 'W'
        elif current_direction == 'W':
            current_direction = 'N'
    elif direction == 2:  # 뒤로 돌아
        if current_direction == 'N':
            current_direction = 'S'
        elif current_direction == 'E':
            current_direction = 'W'
        elif current_direction == 'S':
            current_direction = 'N'
        elif current_direction == 'W':
            current_direction = 'E'
    elif direction == 3:  # 좌향좌
        if current_direction == 'N':
            current_direction = 'W'
        elif current_direction == 'E':
            current_direction = 'N'
        elif current_direction == 'S':
            current_direction = 'E'
        elif current_direction == 'W':
            current_direction = 'S'

# 출력
print(current_direction)

# by gpt