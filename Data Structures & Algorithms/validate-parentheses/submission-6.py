class Solution:
    def isValid(self, s: str) -> bool:

        q = deque()
        for i in s:
            # print ("i = ", i)
            if i != ")" and i != "}" and i != "]":
                q.append(i)
                # print ("q after append = ",q)
            else:
                # print ("q else = ",q)
                if q:
                    if i == ")":
                        if q[-1]!= "(":
                            return False
                    elif i == "}":
                        if q[-1]!= "{":
                            return False
                    elif i == "]":
                        if q[-1]!= "[":
                            return False
                    q.pop()
                else:
                    return False
        if q:
            return False
        return True
