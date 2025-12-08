import pickle
from pathlib import Path
import os
import pandas as pd

def get_projFolder():
    return Path(os.path.dirname(os.path.abspath(__file__))).parent;

def get_resultFolder(datasetName = "None"):
    projectFolder = get_projFolder();
    if datasetName == "None":
        return projectFolder.joinpath(f"Result")
    else:
        return projectFolder.joinpath(f"Result/{datasetName}")

def get_datasetFolder(datasetName):
    projectFolder = get_projFolder();
    return projectFolder.joinpath(f"dataset/{datasetName}")

def get_pklData(datasetName, filterNonsense = False):
    datasetFolder = get_datasetFolder(datasetName)

    if filterNonsense:
        pkl_path = f"{datasetFolder}/{datasetName}-iot-tip_filterNonsense.pkl"
    else:
        pkl_path = f"{datasetFolder}/{datasetName}-iot-tip.pkl"
        
    return get_dict_from_pkl(pkl_path)

def get_dict_from_pkl(path):
    my_dict = None
    with open( path, 'rb') as file:
        my_dict = pickle.load(file)
    
    return my_dict

def get_outFolder(datasetName):
    return Path(f"{get_datasetFolder(datasetName)}/Output")

def get_mappingPath(datasetName):
    return Path(f"{get_datasetFolder(datasetName)}/device_mappings.csv")

def get_rawFolder(datasetName):
    return Path(f"{get_datasetFolder(datasetName)}/RAW")

def get_csvFolder(datasetName):
    return Path(f"{get_datasetFolder(datasetName)}/CSV")

def get_pklPath(datasetName):
    return Path(f"{get_datasetFolder(datasetName)}/{datasetName}-iot-tip.pkl")

def get_datasetJsonPath(datasetName):
    return Path(f"{get_datasetFolder(datasetName)}/{datasetName}-iot-tip.json")

def get_settingCsv(datasetName):
    return Path(f"{get_resultFolder(datasetName)}/lab_result.csv")

class KSetting:
    def __init__(self, id, dataset, method, conversionType, fold, mode, filterNonsense, inverseTrainTest):
        self.id = id
        self.dataset = dataset
        self.method =  method
        self.conversionType = conversionType
        self.fold = fold
        self.mode = mode
        self.filterNonsense = filterNonsense
        self.inverseTrainTest = inverseTrainTest
        
    def getDataDict(self):
        return get_pklData(self.dataset, self.filterNonsense )
    
    def getOutputFolder(self):
        return get_resultFolder(self.dataset)

    def getDetailFolder(self):
        import os 
        if not os.path.exists(self.getOutputFolder().joinpath(f"INDEX-{self.id}")):
            os.makedirs(self.getOutputFolder().joinpath(f"INDEX-{self.id}"))
        return self.getOutputFolder().joinpath(f"INDEX-{self.id}")
    
    def getCMPath(self):
        return self.getDetailFolder().joinpath(f"cm.png")
    
    def getResultMetricPath(self):
        return self.getDetailFolder().joinpath(f"metric.csv")

def get_kSettings(datasetName, lab_index):
    series = pd.read_csv(get_settingCsv(datasetName), index_col=0).loc[lab_index] 
    print("series,", series)
    return KSetting(lab_index, series['Dataset'], series['Method'], series['ConversionType'], series['Fold'], 
                    series['Mode'], series['FilterNonsense'], series['InverseTrainTest'])

if __name__ == "__main__":
    setting = get_kSettings("Aalto", 3)
    print(setting.id)