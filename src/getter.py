import pickle
from pathlib import Path
import os
import pandas as pd

def clear_metric(metric_path):
    if os.path.exists(metric_path):
        os.remove(metric_path)

def get_projFolder():
    return Path(os.path.dirname(os.path.abspath(__file__))).parent;

def get_dataDict(datasetName):
    projectFolder = get_projFolder();

    pkl_path = projectFolder.joinpath(f"dataset/{datasetName}/{datasetName}-iot-tip.pkl")
    return get_dict_from_pkl(pkl_path)

def get_dict_from_pkl(path):
    my_dict = None
    with open( path, 'rb') as file:
        my_dict = pickle.load(file)
    
    return my_dict

def get_outFolder(datasetName):
    projectFolder = get_projFolder();
    return projectFolder.joinpath(f"dataset/{datasetName}/Output")

def get_mappingPath(datasetName):
    projectFolder = get_projFolder();
    return projectFolder.joinpath(f"dataset/{datasetName}/device_mappings.csv")

def get_rawFolder(datasetName):
    projectFolder = get_projFolder();
    return projectFolder.joinpath(f"dataset/{datasetName}/RAW")

def get_csvFolder(datasetName):
    projectFolder = get_projFolder();
    return projectFolder.joinpath(f"dataset/{datasetName}/CSV")

def get_pklPath(datasetName):
    projectFolder = get_projFolder();
    out_path = projectFolder.joinpath(f"dataset/{datasetName}/{datasetName}-iot-tip.pkl")
    print("out_path:", out_path)
    return out_path

def get_datasetJsonPath(datasetName):
    projectFolder = get_projFolder();
    out_path = projectFolder.joinpath(f"dataset/{datasetName}/{datasetName}-iot-tip.json")
    print("out_path:", out_path)
    return out_path


def get_settingCsv(datasetName):
    projectFolder = get_projFolder();
    out_path = projectFolder.joinpath(f"dataset/{datasetName}/Output/lab_result.csv");
    return out_path

class KSetting:
    def __init__(self, id, dataset, method, conversionType, fold, mode):
        self.id = id
        self.dataset = dataset
        self.method =  method
        self.conversionType = conversionType
        self.fold = fold
        self.mode = mode
    
    def getDataDict(self):
        return get_dataDict(self.dataset)
    
    def getOutputFolder(self):
        return get_outFolder(self.dataset)

    def getDetailFolder(self):
        import os 
        if not os.path.exists(self.getOutputFolder().joinpath(f"INDEX-{self.id}")):
            os.makedirs(self.getOutputFolder().joinpath(f"INDEX-{self.id}"))
        return self.getOutputFolder().joinpath(f"INDEX-{self.id}")
    
    def getCMPath(self):
        return self.getDetailFolder().joinpath(f"cm.png")
    
    def getDetailMetric(self):
        return self.getDetailFolder().joinpath(f"metric.csv")

def get_kSettings(datasetName, index):
    series = pd.read_csv(get_settingCsv(datasetName), index_col=0).loc[index] 
    return KSetting(index, series['Dataset'], series['Method'], series['ConversionType'], series['Fold'], series['Mode'])

if __name__ == "__main__":
    setting = get_kSettings("Aalto", 3)
    print(setting.id)