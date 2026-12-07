# 강의자료 퀴즈3
# 모르겠다ㅜㅜ
infile = open("C:/Users/AI-00/Desktop/text_kor.txt","r", encoding='utf=8')
lines = infile.readlines()
print(lines)
for line in lines:
    print(line)
len_line = len(lines)
# for word in lines:
len_word = lines.split('')
# print(len_word)
print(f'라인 수: {len_line}')
print(f'단어 수: {len_word}')
infile.close()
