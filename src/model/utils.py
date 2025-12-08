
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
