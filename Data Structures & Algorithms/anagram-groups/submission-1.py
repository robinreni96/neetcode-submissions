class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # initialize vars

        # base case
        if len(strs) == 1:
          return [strs]
        elif len(strs) == 0:
          return []

        # # check anagram func
        # def anagram(word1, word2):
        #   if len(word1) != len(word2):
        #     return False
          
        #   count = [0] * 26
        #   for i in range(len(s)):
        #     count[ord(word1[i]) - ord("a")] += 1
        #     count[ord(word2[i]) - ord("a")] -= 1
        #   for val in count:
        #     if val != 0:
        #       return False
        #   return True
        word_dict = {}

        for word in strs:
          # sort_word = "".join(sorted(word))
          count = [0] * 26
          for i in range(len(word)):
            count[ord(word[i]) - ord("a")] += 1
          key = tuple(count)
          word_dict.setdefault(key, []).append(word)
        
        final_list = []
        for key, value in word_dict.items():
            final_list.append(value)
        
        return final_list

            