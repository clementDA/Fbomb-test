
import subprocess
import sys
import os

if __name__ == '__main__':
    for _ in range(2):
        subprocess.Popen([sys.executable, os.path.abspath(__file__)])
