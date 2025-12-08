import pandas as pd
import os 
from sklearn.model_selection import KFold
import numpy as np

def clear_file(metric_path):
    if os.path.exists(metric_path):
        os.remove(metric_path)

def fillUniqueClasses(unique_classes, unique_class):
    if unique_classes is None:
        return unique_class
    else:
        return unique_classes

def accumulateCM(confusion_matrix, conf_matrix):
    if confusion_matrix is None:
        confusion_matrix = conf_matrix
    else:
        confusion_matrix += conf_matrix
    return confusion_matrix

def update_MeanMetric(metric_path):
    df = pd.read_csv(metric_path)
    col_mean = df.mean(numeric_only=True)
    df = pd.concat([df, col_mean])
    df.to_csv(metric_path)
    return col_mean

def output_MeanMetric_toLabResult(labResult_path, row_index, col_mean):
    # lab_result 有， 需要将 col_mean 的值填入 第 row_index 行对应的 Mode,Accuracy,Recall,Precision 四列
    df = pd.read_csv(labResult_path, index_col=0)
    df.iloc[row_index-1, 7:11] = col_mean[0:4]
    df.to_csv(labResult_path)

def k_fold_split(dataset_dict, split_num):
    device_index_gen_dict = {}
    
    for device_type, distribution in dataset_dict.items():
        # print(device_type, len(distribution))
        device_index = np.arange(0, len(distribution))
        kf = KFold(n_splits=split_num) # 2:1
        generator = kf.split(device_index)
        device_index_gen_dict[device_type] = generator

    return device_index_gen_dict

def filterDataset_byIndices(dataset_dict, index_dict):
    result_dict = {}

    for device_type, distributions in dataset_dict.items():
        result_dict[device_type] = [distributions[i] for i in index_dict[device_type]]

    return result_dict 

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

import matplotlib.pyplot as plt
import seaborn as sns

def plotCm(confusion_matrix, unique_classes, ksetting):
    plt.figure(figsize=(8, 6))
    sns.heatmap(confusion_matrix, annot=True, fmt='d', cmap='Reds',
    xticklabels=unique_classes, yticklabels=unique_classes)
    plt.xlabel('Predicted')
    plt.ylabel('True')
    plt.title('Confusion Matrix')
    plt.savefig(ksetting.getCMPath(), dpi=300, bbox_inches='tight', pad_inches=0)
