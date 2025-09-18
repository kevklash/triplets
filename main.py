'''
Generate a function that is given an array of numbers and 
returns an array of all the triplets which sum is 0, example:

arr = [-1, 0, 1, 2, -1, -4]
print(three_sum(arr))
# Output: [[-1, -1, 2], [-1, 0, 1]]


'''

def three_sum(arr):
    arr.sort()
    output = []
    length = len(arr)
    for i in range(length - 2):
        if i > 0 and arr[i] == arr[i - 1]:
            continue # ?
        left, right = i + 1, length - 1
        while left < right:
            current = arr[i] + arr[left] + arr[right]
            if current < 0:
                left += 1
            elif current > 0:
                right -= 1
            else:
                output.append([arr[i], arr[left], arr[right]])
                while left < right and arr[left] == arr[left + 1]:
                    left += 1
                while left < right and arr[right] == arr[right - 1]:
                    right -= 1
                left += 1
                right -= 1

    return output

arr = [-1, 0, 1, 2, -1, -4]
print(three_sum(arr))
