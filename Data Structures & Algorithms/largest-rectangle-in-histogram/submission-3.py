class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # (index, height)
        max_area = 0

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                stack_index, stack_height = stack.pop()
                max_area = max(max_area, (i - stack_index) * stack_height)
                start = stack_index
            stack.append((start, h))
        
        for i, h in stack:
            max_area = max(max_area, (len(heights) - i) * h)
        
        return max_area

        """
        stack = [(0, 1),  ]
        i = 0
        start = 0, 1
        stack_index, stack_height = 0, 7
        max_area = 7, 

        [7, 1, 7, 2, 2, 4]
               ^
        """

        