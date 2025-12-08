from model.tip import TIP
import lab.utils as utils
import getter
from time import time


def ExecuteLab(setting:getter.KSetting):

    confusion_matrix = None
    unique_classes = None
    general_duration = 0

    data_dict = setting.getDataDict();
    model = TIP(setting.conversionType, setting.mode,[],[])
    indexDict_gen = utils.k_fold_split(data_dict, setting.fold) 

    utils.clear_file(setting.getResultMetricPath())

    for _ in range(0, setting.fold):

        if setting.inverseTrainTest:
            test_set, train_set = utils.getNext_TrainTest_Data(indexDict_gen, data_dict)
        else:
            train_set, test_set = utils.getNext_TrainTest_Data(indexDict_gen, data_dict)
   
        start_time = time()
        model.train(train_set)
        conf_matrix, unique_class = model.predict(test_set, setting.getResultMetricPath())
        duration = time() - start_time
        general_duration += duration
        
        unique_classes = utils.fillUniqueClasses(unique_classes, unique_class)
        confusion_matrix = utils.accumulateCM(confusion_matrix, conf_matrix)    

    col_mean = utils.update_MeanMetric(setting.getResultMetricPath())
    utils.output_MeanMetric_toLabResult(getter.get_settingCsv(setting.dataset), setting.id, col_mean)
    
    utils.plotCm(confusion_matrix, unique_classes, setting);
    print("setting:", setting.conversionType, "duration:", general_duration)
