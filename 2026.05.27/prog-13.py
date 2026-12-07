outfile = open('names.txt', 'w')
for i in range(4):
    name = input('친구의 이름을 입력하시오: ')
    outfile.write(name + '\n')
outfile.close()
print('names.txt 파일에 이름을 모두 기록했음.')
