"""split.py em tamanho real (1080x1920): mesmos argumentos"""
import os,sys
os.environ["GRANDE"]="1";os.execv(sys.executable,[sys.executable,"split.py"]+sys.argv[1:])
