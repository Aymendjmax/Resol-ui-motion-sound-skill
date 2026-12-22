import json,re,base64,glob,subprocess,urllib.request,os,card
HERE=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(HERE)+'/';os.chdir(HERE)
subprocess.run('npm ci --silent',shell=True,check=True)
def rd(p): return open(R+p,encoding='utf8').read()
def ic(n):
    s=open(f'node_modules/lucide-static/icons/{n}.svg').read(); s=re.sub(r'<!--.*?-->','',s,flags=re.S).strip();h,t=s.split('>',1);return re.sub(r'\s(width|height|class)="[^"]*"','',h).replace('<svg','<svg class="i"')+'>'+t
def br(*ns):
    for n in ns:
        p=f'node_modules/@lobehub/icons-static-svg/icons/{n}.svg'
        if os.path.exists(p): return open(p).read().replace('<svg','<svg class="i"',1)
    print('missing',ns); return ic('terminal')
def uri(p,m): return f'data:{m};base64,'+base64.b64encode(open(R+p,'rb').read()).decode()
h={'Authorization':'Bearer '+os.environ['GITHUB_TOKEN']} if os.environ.get('GITHUB_TOKEN') else {}
try: stars=json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/Aymendjmax/Resol-ui-motion-sound-skill',headers=h),timeout=30))['stargazers_count']
except Exception as e: stars=None;print(e)
EMO=re.compile('[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D]\\s?')
def md(p): return EMO.sub('',rd(p))
pages={'overview':['Overview','README.md'],'start':['Getting started','docs/getting-started.md'],'arch':['Architecture','docs/architecture.md'],'skill':['SKILL.md','resolui/SKILL.md'],'events':['Event catalog','resolui/references/event-catalog.md'],'identity':['Identity recipes','resolui/references/identity-recipes.md'],'interview':['Interview bank','resolui/references/interview-question-bank.md'],'guide':['دليل تصميم الصوت','resolui/references/sound-design-guide-ar.md'],'soundmap':['Clyro sound map','examples/clyro/sound_map.md'],'story':['How we built it','docs/how-we-built-it.md'],'brand':['Brand','docs/brand.md'],'contrib':['Contributing','CONTRIBUTING.md'],'changes':['Changelog','CHANGELOG.md']}
D={k:{'t':t,'f':p,'en':md(p)} for k,(t,p) in pages.items()}
L='en ar es de fr pt-BR ru zh-CN ja ko tr hi id'.split()
for l in L[1:]: D['overview'][l]=md(f'docs/i18n/README.{l}.md')
D['story']['ar']=md('docs/i18n/how-we-built-it.ar.md')
# name|home|docs|title|sub|get|listen|before|after|install|copy|copied|copy md|how
U='''English|Home|Docs|Give silent video a voice|An AI skill that designs soft, frame-synced sound. Every sound is synthesized, no samples.|Install the skill|Hear the difference|Before: silent|After: with sound|Install on your AI agent|Copy|Copied|Copy page as Markdown|How it works
العربية|الرئيسية|التوثيق|امنح الفيديو الصامت صوتاً|مهارة ذكاء اصطناعي تصمم صوتاً ناعماً متزامناً مع كل إطار. كل صوت مولّد برمجياً دون عينات.|ثبّت المهارة|اسمع الفرق|قبل: صامت|بعد: مع الصوت|ثبّتها على وكيلك|نسخ|تم النسخ|نسخ الصفحة بصيغة Markdown|كيف تعمل
Español|Inicio|Docs|Dale voz a tu video mudo|Una skill de IA que diseña sonido suave y sincronizado, sintetizado desde cero.|Instalar la skill|Escucha la diferencia|Antes: mudo|Después: con sonido|Instálala en tu agente|Copiar|Copiado|Copiar como Markdown|Cómo funciona
Deutsch|Start|Doku|Gib stummen Videos eine Stimme|Ein KI-Skill für weiches, bildgenaues Sounddesign, vollständig synthetisiert.|Skill installieren|Hör den Unterschied|Vorher: stumm|Nachher: mit Ton|In deinem Agenten installieren|Kopieren|Kopiert|Als Markdown kopieren|So funktioniert es
Français|Accueil|Docs|Donnez une voix aux vidéos muettes|Une compétence IA pour un son doux et synchronisé, entièrement synthétisé.|Installer la compétence|Écoutez la différence|Avant : muet|Après : sonorisé|Installez sur votre agent|Copier|Copié|Copier en Markdown|Comment ça marche
Português|Início|Docs|Dê voz a vídeos mudos|Uma skill de IA que cria som suave e sincronizado, todo sintetizado.|Instalar a skill|Ouça a diferença|Antes: mudo|Depois: com som|Instale no seu agente|Copiar|Copiado|Copiar como Markdown|Como funciona
Русский|Главная|Документы|Озвучьте немое видео|ИИ-навык для мягкого звука точно в кадр. Всё синтезируется с нуля.|Установить навык|Услышьте разницу|До: без звука|После: со звуком|Установите в агент|Копировать|Скопировано|Копировать как Markdown|Как это работает
简体中文|首页|文档|让无声视频发声|AI 技能：生成柔和、逐帧同步的音效，全部合成。|安装技能|听听区别|之前：无声|之后：有声|安装到你的智能体|复制|已复制|复制为 Markdown|工作原理
日本語|ホーム|ドキュメント|無音の動画に音を|フレーム単位で同期する柔らかな音を合成する AI スキル。|スキルを導入|違いを聴く|導入前：無音|導入後：音あり|エージェントに導入|コピー|コピー済み|Markdown でコピー|仕組み
한국어|홈|문서|무음 영상에 소리를|프레임에 맞춘 부드러운 사운드를 합성하는 AI 스킬.|스킬 설치|차이 들어보기|전: 무음|후: 사운드|에이전트에 설치|복사|복사됨|Markdown으로 복사|작동 방식
Türkçe|Ana sayfa|Belgeler|Sessiz videoya ses verin|Yumuşak, kareye senkron ses tasarlayan bir yapay zeka becerisi.|Beceriyi kur|Farkı dinle|Önce: sessiz|Sonra: sesli|Ajanınıza kurun|Kopyala|Kopyalandı|Markdown olarak kopyala|Nasıl çalışır
हिन्दी|होम|दस्तावेज़|मूक वीडियो को आवाज़ दें|फ़्रेम से मेल खाती मुलायम ध्वनि बनाने वाला AI कौशल।|कौशल इंस्टॉल करें|अंतर सुनें|पहले: मूक|बाद में: ध्वनि|अपने एजेंट में इंस्टॉल करें|कॉपी|कॉपी हुआ|Markdown के रूप में कॉपी|यह कैसे काम करता है
Indonesia|Beranda|Dokumen|Beri suara pada video bisu|Skill AI untuk suara lembut yang sinkron per frame, sepenuhnya disintesis.|Pasang skill|Dengar bedanya|Sebelum: bisu|Sesudah: bersuara|Pasang di agen Anda|Salin|Tersalin|Salin sebagai Markdown|Cara kerja'''
UI={l:r.split('|') for l,r in zip(L,U.split('\n'))}
repo='https://github.com/Aymendjmax/Resol-ui-motion-sound-skill'
def clone(d): return f'git clone {repo}\nmkdir -p {d}\ncp -r Resol-ui-motion-sound-skill/resolui {d}/resolui-motion-sound'
A=[['Claude Code',br('claudecode-color','claude-color'),clone('~/.claude/skills')],['Codex',br('codex-color','codex','openai'),clone('~/.agents/skills')],['Antigravity',br('antigravity-color'),clone('~/.gemini/config/skills')],['Cursor',br('cursor'),clone('~/.cursor/skills')],['Other',ic('boxes'),'npx skills add Aymendjmax/Resol-ui-motion-sound-skill']]
logo={k:uri(f'assets/brand/resolui-logo-{k}.svg','image/svg+xml') for k in ('light','dark')}
data=dict(D=D,U=UI,A=A,I={'copy':ic('copy'),'ok':ic('check')},V=[uri('examples/clyro/source_silent.mp4','video/mp4'),uri('examples/clyro/result_v2_with_sound.mp4','video/mp4')],P=[uri(f'assets/media/poster-{x}.png','image/png') for x in ('before','after')])

def part(t):
    return dict(h=re.findall(r'^## +(.+)$',t,re.M),f=re.findall(r'^- \*\*(.+?)\*\*\s*[—–:：-]*\s*(.+)$',t,re.M)[:4],p=re.findall(r'^\| `(\w+)` \| (.+?) \|\s*$',t,re.M)[:5])
data['R']={l:part(D['overview'][l]) for l in L}
for l,r in data['R'].items(): print(l,len(r['f']),len(r['p']),end='; ')
data['I'].update({k:ic(v) for k,v in dict(play='play',dl='download',menu='menu',globe='languages',sun='sun',moon='moon',x='x',list='list').items()})
data['I'].update({'f%d'%i:ic(n) for i,n in enumerate(['clapperboard','message-circle','audio-waveform','ruler'])})
H=open(os.path.join(HERE,'template.html'),encoding='utf8').read()
H=H.replace('@MARKED@','<script>'+open('node_modules/marked/marked.min.js').read()+'</script>')
for k,v in {'ICON':uri('assets/brand/resolui-icon-dark.svg','image/svg+xml'),'REPO':repo,'GH':br('github'),'STAR':ic('star').replace('class="i"','class="i star"'),'N':'' if stars is None else str(stars),'OGV':str(stars or 0),'SUN':ic('sun'),'MOON':ic('moon'),'LD':logo['dark'],'LL':logo['light'],'DL':ic('download'),'PLAY':ic('play'),'DATA':json.dumps(data,ensure_ascii=False).replace('</','<\\/')}.items(): H=H.replace('@'+k+'@',v)
os.makedirs('dist',exist_ok=True);card.render(os.path.join(HERE,'dist','og.png'),stars);open('dist/.nojekyll','w');open('dist/CNAME','w').write('resol-ui.3ii.us.ci\n');open('dist/index.html','w',encoding='utf8').write(H)
print(len(H)//1024,'KB stars',stars)
