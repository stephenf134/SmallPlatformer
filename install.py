#!/usr/bin/env python3
#
# import requests
# import zipfile
# import io
import os
import sys



def main(argv):
    os.system('cmake --build cmake-build-debug --target clean')
    os.system('cmake --build cmake-build-debug --target SmallPlatformer -j 6')
    os.system('cmake-build-debug/SmallPlatformer')
    return

if __name__ == '__main__':
    main(sys.argv)
