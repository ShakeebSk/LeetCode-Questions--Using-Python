class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        diff=float('inf')
        res=0

        for i in range(0,len(nums)-2):
            j=i+1
            k=len(nums)-1

            while j<k:
                total=nums[i]+nums[j]+nums[k]
                d=abs(target-total)

                if diff>d:
                    diff=d
                    res=total

                if total==target:
                    return res
                if total<target:
                    j+=1
                else:
                    k-=1
        return res
                

        
