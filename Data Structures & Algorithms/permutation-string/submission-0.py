class Solution:
  def checkInclusion(self, s1: str, s2: str) -> bool:
        frq_map = {}
        len_s1 = len(s1)
        curr_count = 0

        for char in s1:
            frq_map[char] = frq_map.get(char, 0) + 1

        left = 0
        right = 0

        while right < len(s2):

            if s2[right] not in frq_map:
                left = right + 1
                curr_count = 0

                frq_map = {}    
                for char in s1:
                    frq_map[char] = frq_map.get(char, 0) + 1

                right += 1
                continue

            frq_map[s2[right]] -= 1
            curr_count += 1

            while frq_map[s2[right]] < 0:
                removed_char = s2[left]
                frq_map[removed_char] += 1
                left += 1
                curr_count -= 1

            if curr_count == len_s1:
                return True

            right += 1

        return False



                

        