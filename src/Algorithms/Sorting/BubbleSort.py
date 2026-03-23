def bubble(arr):
    n=len(arr)
    passes=0
    for i in range(0,n):
        isSwapped=False
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                isSwapped=True
        passes+=1
        if not isSwapped:
            break
    return arr,passes
    
arr=[24,53,69,17,28,36,97,20]
isSorted,passes=bubble(arr)
print(f"Original: {arr}\nSorted: {isSorted} passes: {passes}")