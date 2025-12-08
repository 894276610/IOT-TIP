import lab.uknsplit as uknsplit
import model.tip as TIP
import getter
import lab.utils as utils

def ExecuteUnknown():
    mode = "with-unknown"
    conversion_type = "sqrt-gaussian"
    output_path = getter.get_resultFolder("Aalto").joinpath("unknown-one-meanful-metric.csv")

    utils.clear_file(output_path)

    split_pack = uknsplit.unknown_pack_split()
    for train_data, vali_data, test_data, known_set_devices, unknown_set_devices in split_pack:
        model = TIP.TIP(conversion_type, mode, known_set_devices, unknown_set_devices)

        model.train(train_data)
        model.validate(vali_data)
        model.predict(test_data, output_path)