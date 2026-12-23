class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        good = [False, False, False]
        #这道题只要单独判断每一个triplet能不能用

        for triplet in triplets:
            # 这个 triplet 不能用，因为会超过 target
            if (
                triplet[0] > target[0] or
                triplet[1] > target[1] or
                triplet[2] > target[2]
            ):
                continue

            # 合法 triplet，看看它能不能贡献某一位
            for i in range(3):
                if triplet[i] == target[i]:
                    good[i] = True

        return all(good)