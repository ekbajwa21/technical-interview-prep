""" -----------Notes for Two Pointers------------"""
""" Psudocode for two pointer problems  
function fn(arr):
    left = 0
    right = arr.length - 1

    while left < right:
        Do some logic here depending on the problem
        Do some more logic here to decide on one of the following:
            1. left++
            2. right--
            3. Both left++ and right-- """


def check_if_palindrome(s):
    print("---Checking if " + s + " is a Palindrome!---")
    left = 0 # start at first index
    right = len(s) - 1 # start at last index

    while left < right: # runs until the pointers met each other
        if s[left] != s[right]: # if the chars are not equal, the word is not a palindrome
            print('chars are not equal so ' + s + ' not a palindrome')
            return False 
        #move to pointer toward each other 
        print('chars are equal, move on to the next')
        left += 1 #move the left index one place to the right
        right -= 1#move the right index one place to the left
    
    #if the while loop finishes, the word is a palindrome 
    print(s +' is a Palindrome')
    return True

check_if_palindrome('racecar')
check_if_palindrome('hello')

""" 
Example 2: Given a sorted array of unique integers and a target integer, return true if there exists a pair of numbers that sum to target, false otherwise. This problem is similar to Two Sum. (In Two Sum, the input is not sorted).

For example, given nums = [1, 2, 4, 6, 8, 9, 14, 15] and target = 13, return true because 4 + 9 = 13. """

def check_for_target(nums, target):
    print('---Checking for sums for target ' + str(target) + '.---')
    left = 0 #start at first index
    right = len(nums) - 1 #start at last index

    while left < right: # run untill the pointers meet eachother
        # curr is the current sum
        curr = nums[left] + nums[right] # calculate the sum at current pointers 
        if curr == target: # if target equals the sum, there are two numbers that sum up to the target
            print('There is a sum! ' + str(nums[left]) + '+' + str(nums[right]) + '=' + str(curr))
            return True
        if curr > target: # if the sum is too large
            print(str(curr)+ ' is too large for ' + str(nums[left]) + '+' + str(nums[right]) + ' getting rid of ' + str(nums[right])) 
            right -= 1 #the right pointer is too large to create a sum of the target
        else: #if the sum is too small
            print(str(curr)+ ' is too small for ' + str(nums[left]) + '+' + str(nums[right]) + ' getting rid of ' + str(nums[left])) 
            left += 1 #the left pointer is too small to create a sum of the target 
    
    # if there is no sum found there are no sum to match the target
    print("there is no target sum")
    return False
check_for_target([1, 2, 4, 6, 8, 9, 14, 15],13)
check_for_target([1,2,3,4,5,6,7,8,9,30,40,50], 20)

""" Example 3: Given two sorted integer arrays arr1 and arr2, return a new array that combines both of them and is also sorted. """

def combine(arr1, arr2):
    # ans is the final sorted list 
    ans = []
    i = 0
    j = 0 # start bith pointers at start of both lists 
    print('---started to combine list---')
    while i < len(arr1) and j < len(arr2):  # run until one of the array ends
        if arr1[i] < arr2[j]: # if pointer at list 1 is smaller than pointer at list 2
            ans.append(arr1[i]) # add pointer at list 1
            i += 1 # move pointer at list 1 up one place
            print('added '+ str(arr1[i]) + ' from array 1 to the sorted list')
        else: # if pointer at list 2 is smaller than the pointer at list 1
            ans.append(arr2[j]) #add pointer at list 2 to the sorted list
            print('added '+ str(arr2[j]) + ' from array 2 to the sorted list')
            j += 1 #move the pointer at list 2 up one place 
            
    
    while i < len(arr1): #if array 1 still has numbers
        ans.append(arr1[i]) #add all numbers to the sorted list 
        print('added the rest of Array 1 to the sorted list ')
        i += 1
    
    while j < len(arr2): #if array 2 still has numbers
        ans.append(arr2[j]) #add all numbers to the sorted list
        print('added the rest of Array 2 to the sorted list ')
        j += 1
       

    #return the final sorted list 
    print('the sorted list is '+ str(ans))
    return ans

combine([3,4,5,8,9,10,12,15], [1,2,6,7,11,13])

def isSubsequence(s: str, t: str) -> bool:
    #checking if t is a subsequence of s
    print('---Running isSubsequence---')
    i = 0 #start both pointers at 0 
    j = 0
    while i < len(s) and j < len(t): # run until one of the pointers reaches an end of either string
        if s[i] == t[j]: # if the chars match
            print('char: ' + s[i] + ' found a match')
            i += 1 #move on to the next char in s
        j += 1 #move on to the next chat in t

    return i == len(s) # if the the pointer in s reatched the end of s, t is a subsequence

print('Is Ace a subsequent of abcde:' + str(isSubsequence('ace','abcde')))
