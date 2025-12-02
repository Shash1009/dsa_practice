"""
Docstring for dsa_practice.product-of-array-except-self

Products of Array Except Self

Given an integer array nums, return an array output where output[i] is the product
of all the elements of nums except nums[i].

Each product is guaranteed to fit in a 32-bit integer.

Follow-up: Could you solve it in O(n) time without using the division operation?

Example 1:
    Input: nums = [1,2,4,6]
    Output: [48,24,12,8]

Example 2:
    Input: nums = [-1,0,1,2,3]
    Output: [0,-6,0,0,0]

Constraints:
    2 <= nums.length <= 1000
    -20 <= nums[i] <= 20

Approach (simple explanation):
- We produce the result for each index by multiplying:
    product of all elements to the left of index i  (left product)
    AND
    product of all elements to the right of index i (right product)
- Compute left products in a single left-to-right pass and store them in the output array.
- Compute right products in a single right-to-left pass and multiply into the output array.
- This avoids using division and runs in O(n) time with O(1) extra space (output excluded).

Example walk-through (nums = [1,2,3,4]):
- After left pass (store left products): output = [1,1,2,6]
  (each entry is product of elements strictly left of index)
- Right pass multiplies right-side products:
  iterate from right to left, maintain running right_product
  final output becomes [24,12,8,6]

Complexity:
- Time: O(n) — two passes over the array
- Space: O(1) extra space (output not counted) — uses a few scalar variables

Edge cases:
- Zeros are handled naturally because a zero contributes 0 to products on either side.
- Works for negative numbers and mixed signs.
"""

from typing import List
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # Initialize the output array with 1s.
        # output[i] will hold the product of all elements to the left of i after the first pass,
        # and after the second pass it will be multiplied by the product of elements to the right.
        output = [1] * n
        
        # 1) Left pass: compute product of all elements to the left of each index.
        # left_product holds running product of elements seen so far (to the left).
        left_product = 1
        for i in range(n):
            output[i] = left_product
            # include current element into left_product for next index
            left_product *= nums[i]
        
        # 2) Right pass: compute product of all elements to the right and multiply into output.
        # right_product holds running product of elements seen so far from the right.
        right_product = 1
        for i in range(n - 1, -1, -1):
            # multiply previously stored left product by right_product to get final product excluding nums[i]
            output[i] *= right_product
            # include current element into right_product for the next (leftward) index
            right_product *= nums[i]
        
        return output