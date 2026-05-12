# -*- coding: UTF-8 -*-
from math import log
"""
Parameters:
    无
Returns:
    dataSet - 数据集
    features - 分类属性
    labels - 类别
"""
def createDataSet():
    dataSet = [[0, 0, 0, 0, 'no'],         #数据集
            [0, 0, 0, 1, 'no'],
            [0, 1, 0, 1, 'yes'],
            [0, 1, 1, 0, 'yes'],
            [0, 0, 0, 0, 'no'],
            [1, 0, 0, 0, 'no'],
            [1, 0, 0, 1, 'no'],
            [1, 1, 1, 1, 'yes'],
            [1, 0, 1, 2, 'yes'],
            [1, 0, 1, 2, 'yes'],
            [2, 0, 1, 2, 'yes'],
            [2, 0, 1, 1, 'yes'],
            [2, 1, 0, 1, 'yes'],
            [2, 1, 0, 2, 'yes'],
            [2, 0, 0, 0, 'no']]
    features = ['年龄', '有工作', '有自己的房子', '信贷情况'] #分类属性
    labels = ['不放贷', '放贷']             #类别
    return dataSet, features, labels                #返回数据集，分类属性和类别
"""
函数说明:计算给定数据集的经验熵(香农熵)
Parameters:
    dataSet - 数据集
Returns:
    shannonEnt - 经验熵(香农熵)
"""
def calcShannonEnt(dataSet):
    numEntires = len(dataSet)                        #返回数据集的行数
    labelCounts = {}                                #保存每个标签(Label)出现次数的字典
    #在下面添加代码，对每组特征向量进行统计，得到不同label的计数，并保存到labelCounts中
    for featVec in dataSet:
        currentLabel = featVec[-1]
        if currentLabel not in labelCounts.keys():
            labelCounts[currentLabel]=0
        labelCounts[currentLabel]+=1
    
    shannonEnt = 0.0                                #经验熵(香农熵)
    #在下面添加代码，计算当前数据集基于labelCounts的经验熵，结果存放在shannonEnt中
    for key in labelCounts:
        prob = float(labelCounts[key]) / numEntires # 计算该标签出现的概率
        shannonEnt -= prob * log(prob, 2)

    return shannonEnt        #返回经验熵(香农熵)


"""
函数说明:按照给定特征划分数据集，得到第axis维特征值为value的划分数据子集
Parameters:
    dataSet - 待划分的数据集
    axis - 划分数据集的特征
    value - 需要返回的特征的值
Returns:
    无
"""
def splitDataSet(dataSet, axis, value):       
    retDataSet = []             #创建返回的数据集列表
    #在下面添加代码，将dataSet中第axis维特征等于value的数据取出，存放入retDataSet
    #注意，为方便后面的计算，存放入retDataSet的每一组记录需要去掉axis特征
    for featVec in dataSet:
        if featVec[axis] == value:
            # 去掉axis特征列：将axis前后的切片拼接起来
            reducedFeatVec = featVec[:axis] + featVec[axis+1:]
            retDataSet.append(reducedFeatVec)
    
    return retDataSet     #返回划分后的数据集
"""
函数说明:选择最优特征
Parameters:
    dataSet - 数据集
Returns:
    bestFeature - 信息增益最大的(最优)特征的索引值
"""
def chooseBestFeatureToSplit(dataSet):
    numFeatures = len(dataSet[0]) - 1                    #特征数量
    baseEntropy = calcShannonEnt(dataSet)                 #计算数据集的香农熵
    bestInfoGain = 0.0                                  #信息增益
    bestFeature = -1                                    #最优特征的索引值
    for i in range(numFeatures):                         #遍历所有特征
        #获取dataSet的第i个所有特征
        featList = [example[i] for example in dataSet]
        uniqueVals = set(featList)                         #创建set集合{},元素不可重复
        newEntropy = 0.0                                  #经验条件熵
        #在下方添加代码，计算根据uniqueVals中的特征值划分的数据子集的条件熵，for循环中需要调用splitDataSet函数，结果记录到newEntropy中
        for value in uniqueVals:
            subDataSet = splitDataSet(dataSet, i, value) # 划分数据集
            prob = len(subDataSet) / float(len(dataSet)) # 计算子集权重
            newEntropy += prob * calcShannonEnt(subDataSet) # 累加各子集的熵
        
        infoGain = baseEntropy - newEntropy                     #信息增益
        print("第%d个特征的增益为%.3f" % (i, infoGain))            #打印每个特征的信息增益
        if (infoGain > bestInfoGain):                             #计算信息增益
            bestInfoGain = infoGain                             #更新信息增益，找到最大的信息增益
            bestFeature = i                                     #记录信息增益最大的特征的索引值
    return bestFeature       


"""
函数说明:统计classList中出现此处最多的元素(类标签)
Parameters:
    classList - 类标签列表
Returns:
    sortedClassCount[0][0] - 出现此处最多的元素(类标签)
"""
def majorityCnt(classList):
    classCount = {}
    #在下面添加代码，统计classList每个元素出现的次数，将次数放入classCount中
    for vote in classList:
        if vote not in classCount.keys():
            classCount[vote] = 0
        classCount[vote] += 1
    
    sortedClassCount = sorted(classCount.items(), key = operator.itemgetter(1), reverse = True)        #根据字典的值降序排序
    return sortedClassCount[0][0]                                #返回classList中出现次数最多的元素
"""
函数说明:创建决策树
Parameters:
    dataSet - 训练数据集
    features - 分类属性标签
    featLabels - 存储选择的最优特征标签
Returns:
    myTree - 决策树
"""
def createTree(dataSet, features, featLabels):
    classList = [example[-1] for example in dataSet]            #取分类标签(是否放贷:yes or no)
    if classList.count(classList[0]) == len(classList):            #如果类别完全相同则停止继续划分
        return classList[0]
    if len(dataSet[0]) == 1:                                    #遍历完所有特征时返回出现次数最多的类标签
        return majorityCnt(classList)
    
    #在下面添加代码，选择最优特征（需要调用上文的chooseBestFeatureToSplit函数），最优特征属性为bestFeatLabel
    bestFeat = chooseBestFeatureToSplit(dataSet)
    bestFeatLabel = features[bestFeat]
    featLabels.append(bestFeatLabel)

    myTree = {bestFeatLabel:{}}                            #根据最优特征的标签生成树
    
    #在下面添加代码，删除已经使用的特征属性，求出训练集中所有最优特征属性值，并去掉重复的后记为uniqueVals
    featValues = [example[bestFeat] for example in dataSet]
    uniqueVals = set(featValues)
    del(features[bestFeat])
    
    for value in uniqueVals:    
        subLabels = features[:]        #遍历特征，创建决策树。                       
        myTree[bestFeatLabel][value] = createTree(splitDataSet(dataSet, bestFeat, value), subLabels, featLabels)
    return myTree

"""
函数说明:使用决策树分类
Parameters:
    inputTree - 已经生成的决策树
    featLabels - 存储选择的最优特征标签
    testVec - 测试数据列表，顺序对应最优特征标签
Returns:
    classLabel - 分类结果
"""
def classify(inputTree, featLabels, testVec):
    firstStr = next(iter(inputTree))                                                        #获取决策树结点
    secondDict = inputTree[firstStr]                                                        #下一个字典
    featIndex = featLabels.index(firstStr)   
    
    #在下面添加代码，遍历字典，求出预测的类别为classLabel,提示需要调用classify函数本身
    for key in secondDict.keys():              # 遍历所有分支
        if testVec[featIndex] == key:          # 找到测试数据对应的分支
            if type(secondDict[key]).__name__ == 'dict':
                # 如果还是字典，说明还有下一层判断，递归调用
                classLabel = classify(secondDict[key], featLabels, testVec)
            else:
                # 不是字典，说明已经到叶子节点，直接取值
                classLabel = secondDict[key]
    return classLabel

if __name__ == '__main__':
    dataSet, features, labels = createDataSet()
    print(dataSet)
    print(calcShannonEnt(dataSet))
    print("最优特征索引值:" + str(chooseBestFeatureToSplit(dataSet)))
    featLabels = []
    myTree = createTree(dataSet, features, featLabels)
    print(myTree)
    testVec = [0,1]                                        #测试数据
    result = classify(myTree, featLabels, testVec)
    if result == 'yes':
        print('放贷')
    if result == 'no':
        print('不放贷')