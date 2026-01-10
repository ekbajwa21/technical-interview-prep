""" function fn(arr):
    left = 0
    for (int right = 0; right < arr.length; right++):
        Do some logic to "add" element at arr[right] to window

        while WINDOW_IS_INVALID:
            Do some logic to "remove" element at arr[left] from window
            left++

        Do some logic to update the answer """

# Given an array of positive integers nums and an integer k, find the length of the longest subarray whose sum is less than or equal to k
def find_length(nums, k):
    # curr is the current sum of the window
    #left = left pointer
    #right = right pointer 
    print('---Calculating Length of Longest Subarray whos sum is less than or equal to ' + str(k) + '---')
    left = curr = ans = 0
    for right in range(len(nums)): #Iterate thru length of nums
        print('looking at window ' + str(left)+ ' and ' + str(right))
        curr += nums[right] #add the right index as it is part of the window
        while curr > k: #while the constraint is broken
            curr -= nums[left] #decrement the left index
            left += 1 # move the index to up one
            print('Constraint is broken: new window is ' + str(left)+ ' and ' + str(right))

        ans = max(ans, right - left + 1) #update the max vaild length
    print('largest length is ' + str(ans))
    return ans

find_length([3, 1, 2, 7, 4, 2, 1, 1, 5],8)

""" You are given a binary string s (a string containing only "0" and "1"). You may choose up to one "0" and flip it to a "1". What is the length of the longest substring achievable that contains only "1"?
 """


def find_length_string(s):
    # curr is the current number of zeros in the window
    print('---Calculating the largest substring of 1s that can have a singular 0')
    left = curr = ans = 0 #start at the first index
    for right in range(len(s)): #iterate over the string
        print('looking at rage '+ str(left) + ' and ' + str(right))
        if s[right] == "0": #if we find the first window
            print('found ' + str(curr +1 ) + ' 0s. If 1 continue on')
            curr += 1 #indicate there is already a 0
        while curr > 1: #if there is more than one 0 in the list
            if s[left] == "0": #if we are moving a 0 change the montior variable 
                curr -= 1
            left += 1 #increment the left variable 
            print('Condition broken: looking at rage '+ str(left) + ' and ' + str(right))
        ans = max(ans, right - left + 1) #save the current max 

    print('largest length is ' + str(ans))
    return ans
find_length_string('11001011')

""" Given an array of positive integers nums and an integer k, return the number of subarrays where the product of all the elements in the subarray is strictly less than k. """

def find_products(nums, k):
    if k <= 1: #base case
        return 0
    
    ans = left = 0 #start at first index
    curr = 1 

    for right in range(len(nums)): # iterate over the input
        curr *= nums[right] #find product of window
        while curr >= k: # when the product is more than k
            curr //= nums[left] #divide out the left inded
            left +=1 #increment the left index 
        # add the valid number of subarays to ans
        ans += right - left + 1 
    return ans
