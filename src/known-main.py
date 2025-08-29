from tip import TIP
import utils
import matplotlib.pyplot as plt
import seaborn as sns
import getter
import pandas as pd

def plotCm(confusion_matrix, unique_classes, ksetting:getter.KSetting):
    plt.figure(figsize=(8, 6))
    sns.heatmap(confusion_matrix, annot=True, fmt='d', cmap='Reds',
    xticklabels=unique_classes, yticklabels=unique_classes)
    plt.xlabel('Predicted')
    plt.ylabel('True')
    plt.title('Confusion Matrix')
    plt.savefig(ksetting.getCMPath(), dpi=300, bbox_inches='tight', pad_inches=0)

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
    col_mean = df.mean()
    df = pd.concat([df, col_mean])
    df.to_csv(metric_path)

def Do(setting:getter.KSetting):

    confusion_matrix = None
    unique_classes = None

    data_dict = setting.getDataDict();
    model = TIP(setting.conversionType, setting.mode,[],[])
    indexDict_gen = utils.k_fold_split(data_dict, setting.fold) 

    for _ in range(0, setting.fold):
        train_set, test_set = utils.getNext_TrainTest_Data(indexDict_gen, data_dict)
        model.train(train_set)
        conf_matrix, unique_class = model.predict(test_set, setting.getDetailMetric())

        unique_classes = fillUniqueClasses(unique_classes, unique_class)
        confusion_matrix = accumulateCM(confusion_matrix, conf_matrix)    

    update_MeanMetric(setting.getDetailMetric())
    plotCm(confusion_matrix, unique_classes, setting);

if __name__ == "__main__":
    Do(getter.get_kSettings("Aalto", 1))