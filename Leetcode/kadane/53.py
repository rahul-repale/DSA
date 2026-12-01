def maxSubArray(nums: list[int]) -> int:  
  # Complexity
  # Time - O(n) - because we have used one for loop and it will loop on each item in the nums array
  # Space - O(1) - because we only have used two variables which store int data so it stores constant data
  
  max_sum = nums[0]
  curr_sum = nums[0]
  
  for i in range(1, len(nums)):
    curr_sum = max(nums[i], curr_sum + nums[i])
    max_sum = max(max_sum, curr_sum)
    
  return max_sum

# Return the actual subarray, not just the max sum. Small change, but it forces you to track start/end indices, which is a common interviewer follow-up.

def FollowUpMaxSubArray(nums: list[int]) -> list[int]:
  left = 0
  tempLeft = 0
  right = 1
  
  max_sum = nums[0]
  curr_sum = nums[0]
  
  for i in range(1, len(nums)):
    
    if curr_sum < 0:
      curr_sum = nums[i]
      tempLeft = i
    else: 
      curr_sum += nums[i]
      
    if max_sum < curr_sum:
      max_sum = curr_sum
      right = i+1
      left = tempLeft

  return nums[left: right]
    
    
arr = [0, -4, -2]
print(FollowUpMaxSubArray(arr))