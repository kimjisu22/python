# 선택 정렬 알고리즘
def selection_sort(arr):
    n=len(arr)
    for i in range(n-1):
        for j in range(i+1, n):
            if arr[j]<arr[i]:
                arr[i], arr[j] = arr[j], arr[i] #바로 교환
        print(f'{i+1}회전결과: {arr}')

arr = [5,3,8,4,9,1,6,2,7]
print(f'정렬 전: {arr}')
selection_sort(arr)
print(f'정렬 후: {arr}')