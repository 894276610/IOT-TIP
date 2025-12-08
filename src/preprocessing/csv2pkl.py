import pickle
import pandas as pd
import getter
import collections
import json

def isTrafficTooShort(current_df):
    if len(current_df) < 20:
        return True
    return False

def get_devModel_byName(name):
    mapping_path = getter.get_mappingPath("Aalto")
    mapping_df = pd.read_csv(mapping_path)
    result = mapping_df.loc[mapping_df['Device'] == name, 'Type']
    return result.iloc[0]

def get_mac_byName(name):
    mapping_path = getter.get_mappingPath("Aalto")
    mapping_df = pd.read_csv(mapping_path)
    result = mapping_df.loc[mapping_df['Device'] == name, 'MAC']
    return result.iloc[0]

def update_pklenDistribution(counter_dict, key):
    counter_dict[key] = counter_dict.get(key, 0) + 1

def update_dataset(d, key, value):
    if not d:
        return
    d.setdefault(key, []).append(value)

def extract_signed_len(row, mac):
    len = row.iloc[2]
    src = row.iloc[3]
    dst = row.iloc[4]    
    
    if src == mac:
        return len
    elif dst == mac:
        return -len
    else:
        raise TypeError()
    
def make_pklenDistribution(csv_file, mac):
    df = pd.read_csv(csv_file, sep='@')

    signed_lens = df.apply(lambda row: extract_signed_len(row, mac), axis=1)
    dev_pktlenCounter = collections.Counter(signed_lens)

    return dev_pktlenCounter;

def make_pklenDistribution_filterNonsense(csv_file, mac):
    df = pd.read_csv(csv_file, sep='@')
    if isTrafficTooShort(df):
        return {}; 
    signed_lens = df.apply(lambda row: extract_signed_len(row, mac), axis=1)
    dev_pktlenCounter = collections.Counter(signed_lens)
    return dev_pktlenCounter;
    
def Csv2Pkl(datasetName,filter_nonsense = False):
    csv_folder = getter.get_csvFolder(datasetName) 
    dataset = {}

    for csv_file in csv_folder.rglob("*.csv"):
        device_name = csv_file.parent.stem
        device_model = get_devModel_byName(device_name)


        pktdistCnt = None
        if filter_nonsense:
            pktdistCnt = make_pklenDistribution_filterNonsense(csv_file, get_mac_byName(device_name))
        else:
            pktdistCnt = make_pklenDistribution(csv_file, get_mac_byName(device_name))

        if not pktdistCnt:
            print(device_model)
            continue
        dataset.setdefault(device_model, []).append(pktdistCnt)
    
    out_path = getter.get_pklPath(datasetName)

    if filter_nonsense:
        out_path = out_path.with_name(f"{out_path.stem}_filterNonsense{out_path.suffix}")

    with open(out_path, 'wb') as pkl_file:
        pickle.dump(dataset, pkl_file)

    out_path = getter.get_datasetJsonPath(datasetName)
    if filter_nonsense:
        out_path = out_path.with_name(f"{out_path.stem}_filterNonsense{out_path.suffix}")

    with open(out_path, 'w') as json_file:
        json.dump(dataset, json_file, indent=4)
    
if __name__ == "__main__":
    Csv2Pkl("Aalto", True)