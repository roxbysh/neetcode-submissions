class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct = 1;
        prefixProduct = []
        postfixProduct = [] 
        for i,v in enumerate(nums):
            if i == 0:
                prefixProduct.append(v)
            else:
                prefixProduct.append(prefixProduct[i-1] * v)
        
        for i, v in enumerate(nums[::-1]):
            if i == 0:
                postfixProduct.append(v)
            else:
                postfixProduct.append(postfixProduct[i-1] * v)
        postfixProduct = postfixProduct[::-1]
        res = []
        for i, v in enumerate(nums):
            if i == 0:
                res.append(postfixProduct[i+1])
            elif i == len(nums)-1:
                res.append(prefixProduct[i-1])
            else:
                res.append(prefixProduct[i-1]*postfixProduct[i+1])
        print(prefixProduct)
        print(postfixProduct)
        return res