from lab.execute_lab import ExecuteLab
import getter
from preprocessing.csv2pkl import Csv2Pkl
from preprocessing.pcap2csv import Pcap2Csv
from lab.unknown import ExecuteUnknown

if __name__ == "__main__":

    Pcap2Csv("Aalto")
    Csv2Pkl("Aalto", True)
    Csv2Pkl("Aalto", False)

    for lab_index in range(1,14):
        print(lab_index)
        ExecuteLab(getter.get_kSettings("Aalto", lab_index))
       
    ExecuteUnknown()

    