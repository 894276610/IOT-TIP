import utils
import getter
from collections import defaultdict
from collections import Counter

def _calculate_idf(train_data):
    idf = defaultdict(float)
    pktlen_devFrequency = Counter() 
    device_type_number = len(train_data)

    # pktDist_List = [pktDist1, pktDist2, pktDist3, …]
    for pktDist_List in train_data.values():
        wordSet = set()

        # pktDist = {有向长度1:次数1,  有向长度2:次数2, 有向长度3:次数3… }
        for pktDist in pktDist_List:
            wordSet.update(pktDist.keys())

        pktlen_devFrequency.update(wordSet)

    for key, count in pktlen_devFrequency.items():
        idf[key] = (device_type_number / count) 
    return idf

setting = getter.get_kSettings("Aalto", 1);
data_dict = setting.getDataDict();
indexDict_gen = utils.k_fold_split(data_dict, setting.fold) 
train_set, test_set = utils.getNext_TrainTest_Data(indexDict_gen, data_dict)
_calculate_idf(train_set)