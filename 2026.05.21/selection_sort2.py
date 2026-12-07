def insertion_sort(arr):
    n=len(arr)
    for i in range(1,n):
        key = arr[i]    #key:현재 삽입할 값(정렬할 대상이 되는 값)
        j= i-1          #j: 비교 대상이 되는 index, key보다 왼쪽에 있는 값들의 index

    # 정렬된 부분에서 key보다 큰 값들을 오른쪽으로 이동,
    # j번째 에서 key값보다 작은값을 만나면 while문을 중단
    while j>=0 and key<arr[j]:
        arr[j+1] = arr[j]
        j-=1

    # key가 최종적으로 들어갈 위치(j+1)
    arr[j+1] = key
    print(f'{i}회전결과: {arr}')

arr=[5,3,8,4,9,1,6,2,7]
print(f'정렬 전: {arr}')
insertion_sort(arr)
print(f'정렬 gn: {arr}')

