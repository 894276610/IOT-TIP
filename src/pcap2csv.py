
import os
import getter

def Aalto_ExtractPcap_ToCsv(file_path, csv_folder):

    command = 'tshark -r {} -T fields -E separator=@ -e frame.number '\
                '-e frame.time_epoch -e frame.len -e eth.src -e eth.dst -e ip.ttl ' \
                '-e tcp.srcport -e tcp.dstport -e udp.srcport -e udp.dstport > {}.csv'
    
    device_name = file_path.parent.stem
    setup_stem = file_path.stem
    output_path = csv_folder.joinpath(f"{device_name}/{setup_stem}")

    if not output_path.parent.exists():
        os.mkdir(output_path.parent)
    
    os.system(command.format(file_path, output_path))

def Pcap2Csv(datasetName):

    if datasetName != "Aalto":
        raise ValueError("Dataset name must be 'Aalto'")

    raw_folder = getter.get_rawFolder(datasetName);
    csv_folder = getter.get_csvFolder(datasetName);

    for file_path in raw_folder.rglob("*.pcap"):
        Aalto_ExtractPcap_ToCsv(file_path, csv_folder);