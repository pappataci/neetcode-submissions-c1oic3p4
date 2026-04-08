class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def code_word(word:str) -> tuple:
            occurrences = [0]*26

            def char_to_position(c) -> int:
                return ord(c) - 97

            for current_char in word:
                position = char_to_position(current_char)
                occurrences[position] += 1 

            return tuple(occurrences)

        def update_dict_of_words(codedWord, word, dictOfWords):
            if codedWord in dictOfWords:
                dictOfWords[codedWord].append(word)
            else:
                dictOfWords[codedWord] = [word]
            return dictOfWords

        dict_of_words = {}
        for word in strs:
            coded_word = code_word(word)
            dict_of_words = update_dict_of_words(coded_word, word,
                                dict_of_words)
        print(dict_of_words.values())
        return list(dict_of_words.values())