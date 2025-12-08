from pathlib import Path
import os 

def get_projFolder():
    return Path(os.path.dirname(os.path.abspath(__file__))).parent.parent;


def get_resultFolder():
    return Path(f"{get_projFolder()}/Result")