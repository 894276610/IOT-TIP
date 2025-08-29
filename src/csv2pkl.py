import pickle
import pandas as pd
import getter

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

def update_pklenDistribution(dict, key):
    key_exist = dict.get(key)
    if key_exist is None:
        dict[key] = 1
    else:
        dict[key] += 1

def update_dataset(dict, key, value):

    if len(dict) == 0:
        return

    key_exist = dict.get(key)

    if key_exist is not None:
        dict[key].append(value)
    else:
        dict[key] = [value]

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

def make_device_pklenDistribution_byPath(csv_file, mac):
    device_len_distribution_dict = {}
    df = pd.read_csv(csv_file, sep='@')

    if isTrafficTooShort(df):
        return device_len_distribution_dict; 
    
    for _, row in df.iterrows():
        signed_len = extract_signed_len(row, mac)
        update_pklenDistribution(device_len_distribution_dict, signed_len)
    return device_len_distribution_dict;

# def make_device_pklenDistribution(df, mac):
#     device_len_distribution_dict = {}
#     for _, row in df.iterrows():
#         signed_len = extract_signed_len(row, mac)
#         update_pklenDistribution(device_len_distribution_dict, signed_len)
#     return device_len_distribution_dict;

def Csv2Pkl(datasetName):
    csv_folder = getter.get_csvFolder(datasetName) 
    dataset = {}

    for csv_file in csv_folder.rglob("*.csv"):
        device_name = csv_file.parent.stem
        device_model = get_devModel_byName(device_name)
        device_len_distribution_dict = make_device_pklenDistribution_byPath(csv_file, get_mac_byName(device_name))
        
        update_dataset(dataset, device_model, device_len_distribution_dict)
       
    out_path = getter.get_pklPath(datasetName)
    with open(out_path, 'wb') as pkl_file:
        pickle.dump(dataset, pkl_file)