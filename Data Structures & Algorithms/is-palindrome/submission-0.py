class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s_ls = list(s)
        L, R = 0, len(s_ls)-1

        while(L < R):

          # check alphanumeric
          if not s_ls[L].isalnum():
            L+=1
            continue
          elif not s_ls[R].isalnum():
            print(s_ls[R])
            R-=1
            continue
          
          # non alphanumeric
          if s_ls[L] != s_ls[R]:
            print(s_ls[L])
            print(s_ls[R])
            return False
          else:
            L+=1
            R-=1
        return True