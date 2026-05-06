# interpreter.py

from multiprocessing import context


def run_ck(file_path):
    with open(file_path, "r") as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        # MVP: esegui come Python puro
        exec(line, context)
def jigger(value, to="oz"):
    OZ_TO_ML = 29.5735

    if to == "oz":
        return value / OZ_TO_ML
    elif to == "ml":
        return value * OZ_TO_ML
    else:
        raise ValueError("jigger: use 'oz' or 'ml'")
context = {
    "print": print,
    "jigger": jigger,
}