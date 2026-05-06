# shaker.py

import sys
from interpreter import run_ck

if __name__ == "__main__":
    file = sys.argv[1]
    run_ck(file)