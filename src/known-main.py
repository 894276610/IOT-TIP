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
    col_mean = df.mean(numeric_only=True)
    df = pd.concat([df, col_mean])
    df.to_csv(metric_path)
    return col_mean

def output_MeanMetric_toLabResult(labResult_path, row_index, col_mean):
    # lab_result 有， 需要将 col_mean 的值填入 第 row_index 行对应的 Mode,Accuracy,Recall,Precision 四列
    df = pd.read_csv(labResult_path, index_col=0)
    df.iloc[row_index, 5:9] = col_mean[0:4]
    df.to_csv(labResult_path)

def Do(setting:getter.KSetting):

    confusion_matrix = None
    unique_classes = None

    data_dict = setting.getDataDict();
    model = TIP(setting.conversionType, setting.mode,[],[])
    indexDict_gen = utils.k_fold_split(data_dict, setting.fold) 

    getter.clear_metric(setting.getDetailMetric())

    for _ in range(0, setting.fold):
        train_set, test_set = utils.getNext_TrainTest_Data(indexDict_gen, data_dict)
        model.train(train_set)
        conf_matrix, unique_class = model.predict(test_set, setting.getDetailMetric())

        unique_classes = fillUniqueClasses(unique_classes, unique_class)
        confusion_matrix = accumulateCM(confusion_matrix, conf_matrix)    

    col_mean = update_MeanMetric(setting.getDetailMetric())
    output_MeanMetric_toLabResult(getter.get_settingCsv(setting.dataset), setting.id, col_mean)
   
    plotCm(confusion_matrix, unique_classes, setting);


if __name__ == "__main__":
    Do(getter.get_kSettings("Aalto", 0))
    Do(getter.get_kSettings("Aalto", 1))
    Do(getter.get_kSettings("Aalto", 2))
    Do(getter.get_kSettings("Aalto", 3))
    Do(getter.get_kSettings("Aalto", 4))