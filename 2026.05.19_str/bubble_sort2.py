def bubble_sort(arr):
    n = len(arr)
    for i in range(n-1):
        flag = False #이번 패스에서 교환이 일어났는지 기록하는 플래그
        for j in range(n-1-i):
            if arr[i] > arr[j+1]:
                # 두 요쇼 교환
                arr[j], arr[j+1] = arr[j+1], arr[j]
                flag = True
        print(f'{i+1}회전 결과{data}')

        if not flag: #교환이 한 번도 일어나지 않았으면 이미 정렬 완료 -> 종료
            break

# 예시 사용
data = [5,3,8,4,9,1,6,2,7] # 데이터를 부분 정렬된 [5,3,8,4,9,11,16,12,18]로 변경 실행
print(f'정렬 전 {data}')
bubble_sort(data)
print(f'정렬 후 {data}')