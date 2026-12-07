n1 = 11
n2 = 22
n3 = 33
outfile = open('numbers txt', 'w')
outfile.write(str(n1) + '\n')
outfile.write(str(n2) + '\n')
outfile.write(str(n3) + '\n')
outfile.close()
print('numbers.txt 파일이 생성되었음')

num_list=['11','22','33']
outfile = open('numbers.txt', 'w')
outfile.writelines(num_list)
outfile.close()
print('numbers.txt 파일이 생성되었음')