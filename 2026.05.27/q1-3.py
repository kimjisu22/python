infile=open("C:/Users/AI-00/Desktop/text.txt", "r", encoding='utf-8')
line = infile.readline()
while line != "":
    print(line)
    line = infile.readline()

infile.close()

infile=open("C:/Users/AI-00/Desktop/text.txt","r", encoding='utf-8')
lines=infile.readlines()
print(lines)
for line in lines:
    print(line)
infile.close()

# 파일에 한글이 있어서 에러가 뜨니까 encoding='utf-8'이렇게 넣어서 인코딩을 맞춰주기