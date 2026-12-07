# 자료구조
# 버블정렬
def bubble_sort(arr):
    n = len(arr)
    for i in range(n-1): #j는 패스(pass)번호(0~n-2)
        for j in range(n-1-i): #j는 비교할 인덱스(0~n-2-i)
            if arr[j] > arr[j+1]: #현재 요소와 다음 요소 비교
                temp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = temp
                # arr[j], arr[j+1] = arr[j+1], arr[j] # 스왑
        print(f'{i+1}회전 결과{data}')
data = [5,3,8,4,9,1,6,2,7]
print(f'정렬 전{data}')
bubble_sort(data)
print(f'정혈 후{data}')
# buble_sort함수는 리턴값이 없지만 data리스트가 정렬되어 바뀜