def quickSort(arr, l, r):
    if l < r:
        pivotIndex = partition(arr, l, r)

        quickSort(arr, l, pivotIndex - 1)
        quickSort(arr, pivotIndex + 1, r)

    return arr


def partition(arr, l, r):
    pivot = arr[l]
    i = l + 1
    j = r

    while True:
        while i <= j and arr[i] <= pivot:
            i += 1

        while i <= j and arr[j] > pivot:
            j -= 1

        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break

    # 🔥 MOST IMPORTANT STEP
    arr[l], arr[j] = arr[j], arr[l]

    return j

arr=[24,53,69,17,28,36,97,20]
print(quickSort(arr,0,len(arr)-1))  