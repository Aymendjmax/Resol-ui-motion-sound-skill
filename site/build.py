"""Build the website into site/dist: fetch stars, render the link-preview card, then run build.mjs."""
import json, os, subprocess, sys, urllib.request
import card

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
from readme_strings import LANGS, S

subprocess.run('npm ci --silent', shell=True, check=True)
h = {'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN']} if os.environ.get('GITHUB_TOKEN') else {}
try:
    req = urllib.request.Request('https://api.github.com/repos/Aymendjmax/Resol-ui-motion-sound-skill', headers=h)
    stars = json.load(urllib.request.urlopen(req, timeout=30))['stargazers_count']
except Exception as e:
    stars = None
    print(e)
subprocess.run(['node', 'build.mjs'], check=True, text=True,
               input=json.dumps({'langs': LANGS, 'strings': S, 'stars': stars}))
card.render(os.path.join(HERE, 'dist', 'og.png'), stars)
