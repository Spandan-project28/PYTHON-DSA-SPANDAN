def selection_sort(arr):
    n=len(arr)
    for i in range(0,n):
        min=i
        for j in range(i+1,n):
            if arr[min]>arr[j]:
                min=j
        arr[i],arr[min]=arr[min],arr[i]
    
    return arr

arr=[24,53,69,17,28,36,97,20]
print(selection_sort(arr))
            


            