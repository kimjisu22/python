# # 파일 읽기 메소드: read()
infile = open('D:/scores.txt','r')
lines =  infile.readlines()
for line in lines:
    print(lines)
infile.close()



