# 为了模拟开放世界环境，我们随机将50%的设备分配到已知集
# 剩下的50%分配到未知集。
# 接下来，我们使用已知集中70%的样本训练分类器。
# 然后我们将剩余的30%数据分为测试集和验证集，
# 每个集的大小相等（各占15%）。
# we should keep track with the label of known samples
# if we simply use a list to store samples, the device label will lost
# the structure of data_dict is {device1:[sample1, sample2, sample3...], device2:[sample4, sample5...]}
import random
import getter

def unknown_pack_split():
    split_list = []
    for i in range(0,25):
        split_list.append(unknown_split(i))
    return split_list

def unknown_split(index):
    path1 = "D:/ThesisPack/IOT-TIP-Old/aalto-iottip.pkl"
    data_dict = getter.get_pklData("Aalto")

    # Assuming data_dict is already loaded as per your description
    known_devices = list(data_dict.keys())

    # Splitting devices into known and unknown sets
    # split_index = int(len(known_devices)* 0.5)
    print(f"unknown device index: {index}")
    unknown_set_devices = [known_devices[index]]
    known_set_devices =  [item for i, item in enumerate(known_devices) if i != index]
   
    # Creating training, testing, and validation sets from the known set
    train_data, val_test_data, unknown_data = {}, {}, {}
    un_vali_set, un_test_set = {}, {}
    kn_vali_set, kn_test_set = {}, {}

    for device in unknown_set_devices:
        samples = data_dict[device]
        random.shuffle(samples)

        un_vali_split = int(len(samples) * 0.15)
        un_test_split = int(len(samples) * 0.35)

        if not un_vali_set.get(device):
            un_vali_set[device] = []
        un_vali_set[device].extend(samples[:un_vali_split])

        if not un_test_set.get(device):
            un_test_set[device] = []
        un_test_set[device].extend(samples[un_vali_split: un_vali_split+un_test_split])
        
    for device in known_set_devices:
        samples = data_dict[device]
        random.shuffle(samples)

        train_split = int(len(samples) * 0.5)  # 50% for training
        test_split = int(len(samples) * 0.35)  # 35% for testing, 15% for validation
        
        train_samples = samples[:train_split]
        test_samples = samples[train_split: train_split+test_split]
        vali_samples = samples[train_split+test_split:]
        
        # training
        if not train_data.get(device):
            train_data[device] = []
        train_data[device].extend(train_samples)
        
        # validation and testing
        if not kn_test_set.get(device):
            kn_test_set[device] = []
        kn_test_set[device].extend(test_samples)

        if not kn_vali_set.get(device):
            kn_vali_set[device] = []
        kn_vali_set[device].extend(vali_samples)

    vali_data = {**kn_vali_set, **un_vali_set}
    test_data = {**kn_test_set, **un_test_set}

    # At this point, you have separate dictionaries for training, validation, and testing,
    # each preserving the mapping between devices and their respective samples.

    return (train_data, vali_data, test_data, known_set_devices, unknown_set_devices)

# 这里的70%在popet是数据集随机roll70%，然后从里面筛选50%的已知设备样本。
# 剩下的30%,就是test_data用于验证的，已知设备样本的一半和未知设备样本的一半->验证集合。另外的作为测试集合。
# 在这段代码 667 行附近是关键信息
# 作者使用15%的测试集合，对二分类时候的score进行全面考察，
# 从而得到最佳的分类阈值threshold
# https://github.com/dilawer11/iot-device-fingerprinting/blob/main/src/iotpackage/ModelTraining.py#L626C9-L626C37
