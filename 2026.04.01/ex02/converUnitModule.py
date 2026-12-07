def converUnit(lenNm):

    unitDic = {}

    unitDic['cm'] = lenNm * 0.1
    unitDic['m'] = lenNm * 0.001
    unitDic['inch'] = lenNm * 0.03937
    unitDic['ft'] = lenNm * 0.003281

    return unitDic

def printLength(originalData, lengths):
    for len in lengths.keys():
        print(originalData, 'mm --> ', lengths[len],len)