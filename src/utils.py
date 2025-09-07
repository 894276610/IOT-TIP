from sklearn.model_selection import KFold
import numpy as np

from sklearn import metrics

def normalize_data(data):
    min_val = np.min(data)
    max_val = np.max(data)
    return (data - min_val) / (max_val - min_val)

def concentration_metric(data):
    probs = normalize_data(data)
    probs = np.clip(probs, 1e-10, 1.0)
    
    n_classes = probs.shape[0]
    max_entropy = np.log(n_classes)
    entropy = -np.sum(probs * np.log(probs), axis=0)
    normalized_entropy = entropy / max_entropy
    
    return normalized_entropy

def findOptimalThreshold(fpr, tpr, thresholds):
    points = {}
    for i in range(0, len(thresholds)):
        points[thresholds[i]] = [fpr[i], tpr[i]]
    min = float('inf')
    threshold = None
    for k in points:
        try:
            [[i]] = metrics.pairwise.euclidean_distances([points[k]], [[0,1]])
        except:
            continue
        if i < min:
            min = i
            threshold = k
    return points[threshold][0], points[threshold][1], threshold

def softmax(x):
    e_x = np.exp(x - np.max(x))  # 防止数值溢出 [[3, 5, 6]]
    return e_x / e_x.sum()       # 归一化为概率分布 [[3, 16]]

def filterDataset_byIndices(dataset_dict, index_dict):
    result_dict = {}

    for device_type, distributions in dataset_dict.items():
        result_dict[device_type] = [distributions[i] for i in index_dict[device_type]]

    return result_dict  

def k_fold_split(dataset_dict, split_num):
    device_index_gen_dict = {}
    
    for device_type, distribution in dataset_dict.items():
        # print(device_type, len(distribution))
        device_index = np.arange(0, len(distribution))
        kf = KFold(n_splits=split_num) # 2:1
        generator = kf.split(device_index)
        device_index_gen_dict[device_type] = generator

    return device_index_gen_dict

def getNext_TrainTest_Data(indexDict_gen, data_dict):
    train_index, test_index = getNext_TrainTest_IndexDict(indexDict_gen)
    train_set = filterDataset_byIndices(data_dict, train_index)
    test_set = filterDataset_byIndices(data_dict, test_index)
    return train_set, test_set

def getNext_TrainTest_IndexDict(device_index_gen_dict):
    train_index_dict = {}
    test_index_dict  = {}

    for device_type, index_gen in device_index_gen_dict.items():
        tuple = next(index_gen)
        train_index_dict[device_type] = tuple[0]
        test_index_dict[device_type] = tuple[1]

    return train_index_dict, test_index_dict
