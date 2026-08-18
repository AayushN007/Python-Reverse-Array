def reverse(arr):
    start = 0
    end = (len(arr)-1)
    while start <= end :
        arr[start],arr[end] = arr[end],arr[start]
        start += 1
        end -= 1
    return arr

if __name__ == "__main__":
    arr = [10,20,30,-12,-80]
    res = reverse(arr)
    print(res)


    