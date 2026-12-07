# 완성하기... 리스트 함수를 찾아서 해보기?
infile=open("C:/Users/AI-00/Desktop/scores.txt","r")
lines = infile.readlines()
scores=[]
total = 0
for line in lines:
    scores.append(int(line))

for i in range(len(lines)):
    total += int(scores[i])

avg = float(total/len(scores))
max_score = int(max(lines))
min_score = int(min(lines))

print(f'점수현황: {scores}')
print(f'총점: {total}')
print(f'평균: {avg}')
print(f'최고점: {max_score}')
print(f'최저점: {min_score}')
infile.close()






# total = 0
# for i in range(0,len(lines)):
#     total += int(lines[i])
# print("총점: ",total)
