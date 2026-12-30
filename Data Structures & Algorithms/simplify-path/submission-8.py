
class Solution:
    def simplifyPath(self, path: str) -> str:
        res = ""
        i = 0
        stack = []

        while i < len(path):
            while i < len(path) and path[i] == '/':
                i += 1

            if i >= len(path):
                break

            l = i
            while l < len(path) and path[l] != '/':
                l += 1

            word = path[i:l]

            if word == '..':
                if stack:
                    stack.pop()
            elif word != '.':
                stack.append(word)

            i = l

        for word in stack:
            res += "/" + word

        return res if res else "/"

class Solution:
    def simplifyPath(self, path: str) -> str:
        res = ""
        i = 0
        stack = []

        while i < len(path):
            while i < len(path) and path[i] == '/':
                i += 1

            if i >= len(path):
                break

            l = i
            while l < len(path) and path[l] != '/':
                l += 1

            word = path[i:l]

            if word == '..':
                if stack:
                    stack.pop()
            elif word != '.':
                stack.append(word)

            i = l

        for word in stack:
            res += "/" + word

        return res if res else "/"
