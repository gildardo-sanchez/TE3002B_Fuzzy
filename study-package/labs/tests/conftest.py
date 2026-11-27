import os, sys, pathlib
# Lab modules live one folder up. Instructors can grade another folder with:  LAB_DIR=path/to/folder pytest
sys.path.insert(0, os.environ.get("LAB_DIR", str(pathlib.Path(__file__).resolve().parent.parent)))
