from pathlib import Path
from collections import defaultdict
import math
from sklearn.metrics import confusion_matrix, accuracy_score, recall_score, f1_score, precision_score
from sklearn.metrics import roc_curve, roc_auc_score
from collections import Counter
import pandas as pd
import model.utils as utils
import numpy as np

class TIP:
    def __init__(self, conversion_type, mode, known_devices, unknown_device="No unknown device"):
        self.tf = defaultdict(dict)
        self.idf = defaultdict(float)
        self.tf_idf = defaultdict(dict)
        self.weighted_averages = defaultdict(dict)
        self.conversion_type = conversion_type
        self.mode = mode
        self.known_devices = known_devices
        self.unknown_device = unknown_device
        self.threshold = 0
        self.pscore_list = {}
  
      # {设备名称1：{词1：概率1*此词idf，词2:概率2*此词idf...}，设备名称2：{词3：概率3*此词idf，词4:概率4*此词idf...}...}           
    
    def train(self, train_data):

        self.pscore_list = {}
        self.tf_idf = self._calculate_tf_idf(train_data)
        
        mean_distribution = self._calculate_mean_PktDistribution_dict(train_data)
        self.pscore_list = self.cat_Tfidf_meanDistribution(self.tf_idf, mean_distribution)
        return self.pscore_list

    def _calculate_tf_idf(self, train_data):
        tf_idf = defaultdict(dict)
        self.tf = self._calculate_tf(train_data)
        self.idf = self._calculate_idf(train_data)

        for device_name, tf_key_pairs in self.tf.items():
            for word, word_tf in tf_key_pairs.items():
                tf_idf[device_name][word] =  word_tf * self.idf[word]
        
        return tf_idf

    # {设备名称1：{词1：概率1，词2:概率2...}，设备名称2：{词3：概率3，词4:概率4...}...}
    # 概率 = 计数(仅统计是否出现过这个词，与概率无关）/样本个数
    def _calculate_tf(self, train_data):
        tf = defaultdict(dict)
        for dev_type, samples in train_data.items():
            sample_num = len(samples)
            appear_counter = Counter(word for sample in samples for word in sample)
            tf[dev_type] = {word: count / sample_num for word, count in appear_counter.items()}

        return tf

    # {词1：一类设备中出现至少一次的概率的倒数，词2：一类设备中出现至少一次的概率的倒数，...}
    def _calculate_idf(self, train_data):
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

    def _calculate_mean_PktDistribution_dict(self, train_data): 
        mean_PktDistributions = defaultdict(dict)
        
        for device_model, distribution_list in train_data.items():                     
            mean_PktDistributions[device_model] = self._mean_pktDistribution(distribution_list)

        return mean_PktDistributions 

    # 实际平均频次= 计数/该词出现的样本个数
    def _mean_pktDistribution(self, distribution_list):
        accumulate_probability = defaultdict(int)
        accumulate_count = defaultdict(int)
        for pkt_distribution in distribution_list:          
            for word, word_count in pkt_distribution.items():
                accumulate_probability[word] += word_count
                accumulate_count[word] += 1
        return {key: accumulate_probability[key] / accumulate_count[key] for key in accumulate_probability}

    # {设备名称1：{词1：(tf_idf，mean_distribution)，词2: (tf_idf，mean_distribution)...}，
    # 设备名称2：{词3： (tf_idf，mean_distribution) ，词4: (tf_idf，mean_distribution)...}...}

    def cat_Tfidf_meanDistribution(self, tf_idf, mean_distribution):
        pscore_list = defaultdict(dict)
        for device, device_tf_idf in tf_idf.items():
            pscore_list[device] = {
                key: (device_tf_idf[key], mean_distribution[device][key]) 
                for key in device_tf_idf if key in mean_distribution[device]
            }
        return pscore_list

    def predict(self, test_set, metric_path):
        
        y_true = []
        y_pred = []

        for device, pkt_distributions in test_set.items():
            device_y_true = []
            device_y_pred = []
            device_y_pred_device = []
            
            if self.mode == "with-unknown":
                device_y_true, device_y_pred_device, _ = self._predict_device_with_unknown(device, pkt_distributions)
                device_y_pred = ["unknown" if dev == "unknown" else "known" for dev in device_y_pred_device]
            else:
                device_y_true, device_y_pred = self._predict_device(device, pkt_distributions)

            y_true.extend(device_y_true)
            y_pred.extend(device_y_pred)

        new_row = self._get_dfRow_Metric(self.unknown_device, y_true, y_pred)    
        self._concate_metricRow(metric_path, new_row)

        conf_matrix = confusion_matrix(y_true, y_pred)
        unique_classes = np.unique(y_true)

        return conf_matrix, unique_classes
    
    def _get_dfRow_Metric(self, unknown_device, y_true, y_pred):

        metrics = {
        'Accuracy': accuracy_score(y_true, y_pred),
        'Recall (Macro)': recall_score(y_true, y_pred, average='macro', zero_division=0),
        'Precision (Macro)': precision_score(y_true, y_pred, average='macro',zero_division=0),
        'F1 Score (Macro)': f1_score(y_true, y_pred, average='macro', zero_division=0)
        }

        data = {k: [f"{v:.4f}"] for k, v in metrics.items()}
        data['unknown device'] = unknown_device
        if len(data['unknown device']) == 0:
            data['unknown device'] = ["No unknown device"]

        return pd.DataFrame(data) 

    def _concate_metricRow(self, metricPath, newRow):
        try:    
            df = pd.read_csv(metricPath)
            df = pd.concat([df, newRow], ignore_index=True)
        except FileNotFoundError:
            df = newRow

        df.to_csv(metricPath, index=False)
        
    def _conversion(self, val_1, val_2, name):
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
            if(abs_val <= 0.01):
                return 1
            return 0.5* math.log2(1/abs_val)

    def _predict_device_with_unknown(self, device, pkt_distributions):

        devices = sorted(self.pscore_list.keys())
        y_true = []
        y_pred = []
        y_concen = []

        for distribution in pkt_distributions:
            
            raw_scores = self._get_devScores_of_distribution(distribution, self.pscore_list)
            probabilities = self._get_devProbabilities_of_distribution(raw_scores)
            concentration = utils.concentration_metric(raw_scores)

            # 4. if concentration < threshold then it is unknown device
            if concentration > self.threshold: # it is a general entropy should be large
                selected_device = "unknown"
            else:
                # 5. select a known device
                valid_probs = [(prob, idx) for idx, prob in enumerate(probabilities)]
                max_prob, max_idx = max(valid_probs, key=lambda x: x[0])  # 取最大概率 
                selected_device = devices[max_idx]
            
            if device in self.unknown_device:
                y_true.append("unknown")
            else:
                y_true.append("known")
            
            y_pred.append(selected_device)
            y_concen.append(concentration)
            
        return y_true, y_pred, y_concen

    def _get_devScores_of_distribution(self, distribution, pscore_list):
        devices = sorted(self.pscore_list.keys())
        raw_scores = [self._compute_score(distribution, pscore_list[dev]) for dev in devices]
        return raw_scores;
    
    def _get_devProbabilities_of_distribution(self, raw_scores):
        return utils.softmax(raw_scores)

    def _predict_device(self, true_device, pkt_distributions):

        y_true = []
        y_pred = []

        for distribution in pkt_distributions:
            updated_score_max, pred_dev = self._predict_distribution(distribution, self.pscore_list);
            y_true.append(true_device)
            y_pred.append(pred_dev)          

        return y_true, y_pred

    def _predict_distribution(self, distribution, pscore_list):
        
        updated_pred_device = "";
        updated_score_max = -10000;

        for dev in pscore_list.keys():
            
            currentScore = self._compute_score(distribution, pscore_list[dev])
            if currentScore > updated_score_max:
                
                updated_score_max = currentScore
                updated_pred_device = dev
        
        return updated_score_max, updated_pred_device;

    def _compute_score(self, entry, precomputed_device):
        score = 0
        for key, times in entry.items():
            if key in precomputed_device:
                tf_score, avg_times = precomputed_device[key]
                prob_score = self._conversion(avg_times, times, self.conversion_type)        
                score += prob_score * tf_score
            else:
            #elif self.conversion_type == "sqrt-linear" or self.conversion_type == "linear":
                prob_score = self._conversion(0, times, self.conversion_type)        
                score += prob_score * self.idf[key]


        return score/len(entry)
    
    def validate(self, vali_set):
        
        y_true = []
        y_concen = []
        for device, entries in vali_set.items():
            known_unknown = []
            device_concen = []
            
            known_unknown, _, device_concen = self._predict_device_with_unknown(device, entries)
            print(f"device {device} - {device in self.known_devices} and {device_concen}")
            y_true.extend(known_unknown)
            y_concen.extend(device_concen)

        y_val_true_binary = [0 if dev == "known" else 1 for dev in y_true]
        y_scores_val = y_concen
                
        fpr, tpr, threshold = roc_curve(y_val_true_binary, y_scores_val)
        auc_score = roc_auc_score(y_val_true_binary, y_scores_val)
        optFPR, optTPR, optThreshold = utils.findOptimalThreshold(fpr, tpr, threshold)

        self.threshold = optThreshold
        return auc_score, optFPR, optTPR, optThreshold   
       
