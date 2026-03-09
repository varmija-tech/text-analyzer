import string
from nltk.corpus import stopwords
def remove_punctuation_loop(input_string):
    return "".join(char for char in input_string if char not in string.punctuation)    

stop_words = set(stopwords.words('english'))
input_string=input("Enter the text:")
text_without_punct = remove_punctuation_loop(input_string)
text=text_without_punct.lower()
words=text.split()
filtered_words = [word for word in words if word not in stop_words]
print("Words: ",words)
print("Filtered words: ", filtered_words)
if len(filtered_words)!=0:
   word_count=len(filtered_words)
   char_count=0
   for i in filtered_words:
       char_count+=len(i)
   print("total words: ", word_count)
   print("total characters: ", char_count)
   freq={}
   for w in filtered_words:
       freq[w]=freq.get(w,0)+1
   word_len=0
   long_word=""
   for w in filtered_words:
      if len(w)>word_len:
          word_len=len(w)
          long_word=w
   print("Longest word: ", long_word,"(",word_len, ")" )
   print("Average word length: ", (char_count/word_count))
   sorted_dict_desc = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
   first_three = dict(list(sorted_dict_desc.items())[:3])
   print("Three most repeated words: ")
   print(first_three)
   char_freq={}
   for w in filtered_words:
      for char in w:
          char_freq[char]=char_freq.get(char,0)+1
   print("Character frequency: ", char_freq)
   res2=max(char_freq,key=char_freq.get)
   print("Most frequent character: ", res2)

else:
    print("no meaningful words found:(")