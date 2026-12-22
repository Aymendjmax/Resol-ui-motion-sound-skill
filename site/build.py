"""Build the website into site/dist: install packages, then run build.mjs."""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
from readme_strings import LANGS, S

subprocess.run('npm ci --silent', shell=True, check=True)
subprocess.run(['node', 'build.mjs'], check=True, text=True,
               input=json.dumps({'langs': LANGS, 'strings': S}))
