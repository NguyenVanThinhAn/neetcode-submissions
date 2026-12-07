class Solution:
    def isValid(self, s: str) -> bool:
        sMap = {
            "(":")",
            "[":"]",
            "{":"}",
        }
        temp = [];

        if not sMap.get(s[0]) or len(s) <= 1:
            return False;

        for i in range(len(s)):
            if sMap.get(s[i]):
                temp.append(s[i]);
            elif len(temp) > 0:
                if (sMap.get(temp[-1])) == s[i]:
                    temp.pop(-1);
                else:
                    return False;
            else:
                return False;
        if len(temp) == 0:
            return True;
        else:
            return False;
