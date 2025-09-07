
import os
import getter


def extractPcap(pcap_path, csv_path):
    
    command = 'tshark -r {} -T fields -E separator=@ -e frame.number '\
                '-e frame.time_epoch -e frame.len -e eth.src -e eth.dst -e ip.ttl ' \
                '-e tcp.srcport -e tcp.dstport -e udp.srcport -e udp.dstport > {}'

    os.system(command.format(pcap_path, csv_path))

def aaltoPcap_ToCsv(raw_root, csv_root):
    
    for file_path in raw_root.rglob("*.pcap"):

        device_name = file_path.parent.stem
        setup_series = file_path.stem
        output_path = csv_root.joinpath(f"{device_name}/{setup_series}.csv")
        output_folder = output_path.parent

        os.makedirs(output_folder, exist_ok=True)
        extractPcap(file_path, output_path)

def Pcap2Csv(datasetName):

    if datasetName != "Aalto":
        raise ValueError("Dataset name must be 'Aalto'")

    raw_folder = getter.get_rawFolder(datasetName);
    csv_folder = getter.get_csvFolder(datasetName);

    aaltoPcap_ToCsv(raw_folder, csv_folder);

if __name__ == "__main__":

    Pcap2Csv("Aalto")