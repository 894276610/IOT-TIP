import getter
import utils
from tip import TIP
import json

def output_idf(model):
    with open("idf.json", "w") as f:
        json.dump(model.idf, f, indent=4)

def output_tf(model):

    with open("aria_tf.json", "w") as f:
        json.dump(model.tf["Aria"], f, indent=4)

    with open("DLinkDayCam_tf.json", "w") as f:
        json.dump(model.tf["D-LinkDayCam"], f, indent=4)

def output_pscore_list(pscore_list):
    with open("aria_pscore_list.json", "w") as f:
        json.dump(pscore_list["Aria"], f, indent=4)
    
    with open("DLinkDayCam_pscore_list.json", "w") as f:
        json.dump(pscore_list["D-LinkDayCam"], f, indent=4)

def output_tfidf_list(tfidf_list):
    with open("aria_tfidf_list.json", "w") as f:
        json.dump(tfidf_list["Aria"], f, indent=4)

    with open("DLinkDayCam_tfidf_list.json", "w") as f:
        json.dump(tfidf_list["D-LinkDayCam"], f, indent=4)

def change_currentdir():
    import os
    current_file_path = os.path.dirname(os.path.abspath(__file__))
    from pathlib import Path
    current_file_path = Path(current_file_path).parent.joinpath("validProcess")
    os.chdir(current_file_path)

def conversion( val_1, val_2, name):
    import math
    if name == "gaussian":
        return math.exp(-(val_1-val_2)**2)
    elif name == "linear":
        return -abs(val_1-val_2)
    elif name == "sqrt-gaussian":
        return math.exp(-(math.sqrt(val_1)-math.sqrt(val_2))**2)
    elif name == "sqrt-linear":
        return -abs(math.sqrt(val_1)-math.sqrt(val_2))
    elif name == "inverse-log":
        abs_val = abs(math.sqrt(val_1) - math.sqrt(val_2))
        if(abs_val == 0):
            abs_val = 0.01
        return 0.1*math.log2(1/abs_val)
    elif name == "separate":
        abs_val = abs(math.sqrt(val_1) - math.sqrt(val_2))
        if(abs_val == 0):
            abs_val = 0.001
        return math.log2(1/abs_val)
def compute_score(entry, pscore_list_device, conversion_type):
    
    score = 0
    for key, times in entry.items():
        if key in pscore_list_device:
            tf_score, avg_times = pscore_list_device[key]
            prob_score = conversion(avg_times, times, conversion_type)        
            score += prob_score * tf_score
            print("key=", key, "score=", prob_score * tf_score)

    return score/len(entry)
    
def validate_sqrtlinear_wrongReason():
    setting = getter.get_kSettings("Aalto", 1)
    data_dict = setting.getDataDict();

    model = TIP(setting.conversionType, setting.mode,[],[])
    indexDict_gen = utils.k_fold_split(data_dict, setting.fold) 

    getter.clear_metric(setting.getDetailMetric())

    train_set, test_set = utils.getNext_TrainTest_Data(indexDict_gen, data_dict)
    model.train(train_set)
   
    # change_currentdir()
    # output_pscore_list(model.pscore_list)
    # output_tfidf_list(model.tf_idf)
    # output_tf(model)
    # output_idf(model)

    aria_entries = test_set["Aria"]
    # print(aria_entries[1])
    print("compute_score, true device=aria, pscorelist device=aria, conversion_type=sqrt-linear")
    compute_score(aria_entries[1], model.pscore_list["Aria"], "sqrt-linear")
    print("compute_score, true device=aria, pscorelist device=D-LinkDayCam, conversion_type=sqrt-linear")
    compute_score(aria_entries[1], model.pscore_list["D-LinkDayCam"], "sqrt-linear")

    # conf_matrix, unique_class = model.predict(test_set, setting.getDetailMetric())

validate_sqrtlinear_wrongReason()