class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        digit2char = {
            "2": ["a","b","c"],
            "3": ["d","e","f"],
            "4": ["g","h","i"],
            "5": ["j","k","l"],
            "6": ["m","n","o"],
            "7": ["p","q","r","s"],
            "8": ["t","u","v"],
            "9": ["w","x","y","z"]
        }
        res = []

        def dfs(subdigits, charArray):
            nonlocal res
            if not subdigits:
                res.append(charArray)
                return
            for char in digit2char[subdigits[0]]:
                dfs(subdigits[1:], charArray + char)
        dfs(digits, "")
        return res
