// Static site generator: every page is real HTML, so it paints before any script runs.
import fs from 'node:fs';
import path from 'node:path';
import MarkdownIt from 'markdown-it';
import hljs from 'highlight.js';
import UI from './i18n.mjs';

const HERE = path.dirname(new URL(import.meta.url).pathname), ROOT = path.join(HERE, '..'), OUT = path.join(HERE, 'dist'), NM = path.join(HERE, 'node_modules');
const { langs, strings } = JSON.parse(fs.readFileSync(0, 'utf8'));
const REPO = 'https://github.com/Aymendjmax/Resol-ui-motion-sound-skill', SITE = 'https://www.resolui.of.to';
// Rendered hourly by github.com/Aymendjmax/resolui-social-cover, so star changes never rebuild the site.
const COVER = 'https://raw.githubusercontent.com/Aymendjmax/resolui-social-cover/main/cover.png';
const read = p => fs.readFileSync(path.join(ROOT, p), 'utf8'), exists = p => fs.existsSync(path.join(ROOT, p));
const write = (p, s) => { fs.mkdirSync(path.dirname(path.join(OUT, p)), { recursive: true }); fs.writeFileSync(path.join(OUT, p), s); };
const copy = (from, to) => { fs.mkdirSync(path.dirname(path.join(OUT, to)), { recursive: true }); fs.copyFileSync(from, path.join(OUT, to)); };
const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const svg = f => fs.readFileSync(f, 'utf8').replace(/<!--[\s\S]*?-->/g, '').trim().replace(/<svg[^>]*>/, h => h.replace(/\s(width|height|class)="[^"]*"/g, '').replace('<svg', '<svg class="i" aria-hidden="true"'));
const ic = n => svg(path.join(NM, `lucide-static/icons/${n}.svg`));
const brand = (...ns) => { for (const n of ns) { const f = path.join(NM, `@lobehub/icons-static-svg/icons/${n}.svg`); if (fs.existsSync(f)) return svg(f); } return ic('terminal'); };

/* ---------- markdown ---------- */
const hl = (code, lang) => hljs.getLanguage(lang) ? hljs.highlight(code, { language: lang }).value : esc(code);
const codeBlock = (code, lang, label) => `<div class="code" dir="ltr"><div class="bar"><span>${lang || 'text'}</span><button class="cp" type="button">${ic('copy')}<span>${label}</span></button></div><pre><code class="hljs">${hl(code, lang)}</code></pre></div>`;
const md = new MarkdownIt({ html: true, linkify: true });
md.renderer.rules.fence = (t, i, o, env) => {
  const lang = t[i].info.trim().split(/\s+/)[0];
  if (lang === 'mermaid') { env.mermaid = true; return `<pre class="mermaid" dir="ltr">${esc(t[i].content)}</pre>`; }
  return codeBlock(t[i].content.replace(/\n$/, ''), lang, env.copy);
};
md.renderer.rules.table_open = () => '<div class="table"><table>';
md.renderer.rules.table_close = () => '</table></div>';

/* ---------- documents ---------- */
const GROUPS = [
  ['gStart', [['overview', 'README.md'], ['start', 'docs/start/getting-started.md']]],
  ['gSkill', [['skill', 'resolui/SKILL.md'], ['events', 'resolui/references/event-catalog.md'], ['identity', 'resolui/references/identity-recipes.md'], ['interview', 'resolui/references/interview-question-bank.md'], ['craft', 'resolui/references/craft.md'], ['sources', 'resolui/references/sources.md']]],
  ['gGuides', [['guide', 'docs/guides/sound-design-guide-ar.md'], ['story', 'docs/guides/how-we-built-it.md'], ['soundmap', 'examples/clyro/sound_map.md']]],
  ['gProject', [['arch', 'docs/project/architecture.md'], ['brand', 'docs/project/brand.md'], ['contrib', 'CONTRIBUTING.md'], ['changes', 'CHANGELOG.md']]],
];
const PAGES = GROUPS.flatMap(g => g[1]);
const source = (slug, file, l) => {
  if (l === 'en' && slug === 'guide') {
    const tr = 'docs/i18n/en/guides/sound-design-guide-ar.md';
    if (exists(tr)) return [tr, 'en'];
  }
  if (l !== 'en') {
    const rel = slug === 'overview' ? 'README.md' : file.startsWith('docs/') ? file.slice(5)
      : file.startsWith('resolui/') ? `skill/${path.posix.basename(file)}`
      : { soundmap: 'guides/sound_map.md', contrib: 'project/contributing.md', changes: 'project/changelog.md' }[slug];
    const tr = `docs/i18n/${l}/${rel}`;
    if (exists(tr)) return [tr, l];
  }
  return [file, slug === 'guide' ? 'ar' : 'en'];
};
const title = (slug, l) => {
  const s = strings[l], u = UI[l];
  return { overview: u.overview, start: s.d_start, skill: s.d_ai, events: s.d_cat, identity: s.d_rec, interview: s.d_int, guide: s.d_theory, story: s.d_built, soundmap: u.soundmap, arch: s.d_arch, brand: s.d_brand, contrib: u.contrib, changes: u.changes, craft: u.craft, sources: u.sources }[slug];
};
const EMOJI = /[\u{1F000}-\u{1FAFF}\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D]\s?/gu;
const linkMap = new Map();
for (const [slug, file] of PAGES) for (const [l] of langs) linkMap.set(source(slug, file, l)[0], slug);

function render(slug, src, root, l) {
  let t = read(src).replace(/^---\n[\s\S]*?\n---/, '').replace(EMOJI, '');
  // drop the GitHub-only header, images and the video table (never inside code fences)
  t = t.split(/(^```[\s\S]*?^```)/m).map((p, i) => i % 2 ? p : p.replace(/<div align="center">[\s\S]*?<\/div>/, '').replace(/<table>[\s\S]*?<\/table>/g, '').replace(/<picture>[\s\S]*?<\/picture>/g, '').replace(/!\[[^\]]*\]\([^)]*\)/g, '').replace(/<div dir="rtl" align="right">|<\/div>/g, '')).join('');
  const env = { copy: UI[l].copy };
  const html = md.render(t, env).replace(/href="([^"]+)"/g, (m, h) => {
    if (/^(https?:|mailto:|#)/.test(h)) return m;
    const [p, frag] = h.split('#'), target = path.posix.normalize(path.posix.join(path.posix.dirname(src), p));
    const to = linkMap.get(target);
    return `href="${to ? `${root}${l === 'ar' ? '' : l + '/'}docs/${to}/` : `${REPO}/blob/main/${target}`}${frag ? '#' + frag : ''}"`;
  });
  return { html, mermaid: env.mermaid, raw: read(src) };
}

/* ---------- shell ---------- */
const prefix = l => l === 'ar' ? '' : l + '/';   // Arabic is the default language at "/"
const AUTHOR = { '@type': 'Person', name: 'Akio', alternateName: 'Aymendjmax', url: 'https://github.com/Aymendjmax' };
const plain = h => h.replace(/<[^>]+>/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
// first real paragraph of a doc, cut at a word boundary
function summary(html) {
  const t = [...html.matchAll(/<p[^>]*>([\s\S]*?)<\/p>/g)].map(m => plain(m[1])).find(x => x.length > 50);
  return !t ? '' : t.length <= 160 ? t : t.slice(0, 160).replace(/\s+\S*$/, '') + '…';
}
// exactly one h1 per document
function oneH1(html, fallback) {
  let n = 0;
  const out = html.replace(/<(\/?)h1(?=[\s>])/g, (m, c) => { if (!c) n++; return n > 1 ? `<${c}h2` : m; });
  return n ? out : `<h1>${esc(fallback)}</h1>${out}`;
}
function seo(l, route, heading, desc) {
  const url = `${SITE}/${prefix(l)}${route}`, home = `${SITE}/${prefix(l)}`;
  const alt = langs.map(([c]) => `<link rel="alternate" hreflang="${c}" href="${SITE}/${prefix(c)}${route}">`).join('')
    + `<link rel="alternate" hreflang="x-default" href="${SITE}/en/${route}">`;
  const graph = route ? [
    { '@type': 'TechArticle', headline: heading, description: desc, url, inLanguage: l, author: AUTHOR },
    { '@type': 'BreadcrumbList', itemListElement: [['Resolui', home], [UI[l].docs, `${home}docs/overview/`], [heading, url]].map(([name, item], i) => ({ '@type': 'ListItem', position: i + 1, name, item })) },
  ] : [
    { '@type': 'WebSite', name: 'Resolui', alternateName: 'Resolui by Akio', url: `${SITE}/` },
    { '@type': 'SoftwareSourceCode', name: 'Resolui', description: desc, url, codeRepository: REPO, inLanguage: l, license: 'https://opensource.org/licenses/MIT', author: AUTHOR },
  ];
  return `${alt}<meta name="author" content="Akio"><meta property="og:site_name" content="Resolui by Akio"><script type="application/ld+json">${JSON.stringify({ '@context': 'https://schema.org', '@graph': graph }).replace(/</g, '\\u003c')}</script>`;
}
function shell({ l, rel, route, heading, main, mermaid, desc }) {
  desc = desc || UI[l].sub;
  const u = UI[l], dir = l === 'ar' ? 'rtl' : 'ltr';
  const menu = langs.map(([c, n]) => `<a href="${rel}${prefix(c)}${route}" data-lang="${c}" lang="${c}"${c === l ? ' class="on"' : ''}>${n}</a>`).join('');
  const home = `${rel}${prefix(l)}`;
  const redirect = l === 'ar' && !route && rel === '' ? `var h=location.hash;if(h.indexOf('#docs-')==0)location.replace('docs/'+h.slice(6)+'/');else{var s=localStorage.getItem('l');if(s&&s!='ar'&&${JSON.stringify(langs.map(x => x[0]))}.indexOf(s)>-1)location.replace(s+'/'+h)}` : '';
  return `<!doctype html><html lang="${l}" dir="${dir}" data-theme="dark"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>${esc(heading)} | Resolui by Akio</title><meta name="description" content="${esc(desc)}">
${seo(l, route, heading, desc)}
<link rel="canonical" href="${SITE}/${prefix(l)}${route}">
<meta property="og:type" content="website"><meta property="og:url" content="${SITE}/${prefix(l)}${route}"><meta property="og:title" content="Resolui | ${esc(u.title)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:image" content="${COVER}"><meta property="og:image:width" content="1280"><meta property="og:image:height" content="640"><meta name="twitter:card" content="summary_large_image">
<script>try{var t=localStorage.getItem('t');if(t)document.documentElement.dataset.theme=t;${redirect}}catch(e){}</script>
<link rel="icon" href="${rel}assets/icon.svg"><link rel="preload" href="${rel}assets/fonts/${l === 'ar' ? 'ibm-plex-sans-arabic-arabic' : 'sora-latin'}-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="${rel}assets/app.css"><script src="${rel}assets/app.js" defer></script></head>
<body>
<div class="bg" aria-hidden="true"><i></i><i></i><i></i></div>
<header class="glass"><a class="brand" href="${home}"><img class="logo-d" src="${rel}assets/logo-dark.svg" alt="Resolui" width="112" height="32"><img class="logo-l" src="${rel}assets/logo-light.svg" alt="Resolui" width="112" height="32"></a>
<a class="tool" href="${home}docs/overview/" aria-label="${u.docs}">${ic('book-open')}<span class="wide">${u.docs}</span></a>
<a class="tool" href="${REPO}" target="_blank" rel="noopener" aria-label="GitHub">${brand('github')}${ic('star').replace('class="i"', 'class="i star"')}<span id="stars"></span></a>
<details class="langs"><summary class="tool" aria-label="Language">${ic('languages')}<span>${l.slice(0, 2).toUpperCase()}</span></summary><div class="menu">${menu}</div></details>
<button class="tool" id="theme" type="button" aria-label="Theme"><span class="sun">${ic('sun')}</span><span class="moon">${ic('moon')}</span></button></header>
<main data-copied="${esc(u.copied)}">${main}</main>
<footer>Resolui by <a href="https://github.com/Aymendjmax" rel="author">Akio</a>, MIT License</footer>
${mermaid ? `<script src="https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.min.js" defer></script>` : ''}
</body></html>`;
}

/* ---------- home ---------- */
function home(l, rel) {
  const s = strings[l], u = UI[l];
  const clone = d => `git clone ${REPO}\nmkdir -p ${d}\ncp -r Resol-ui-motion-sound-skill/resolui ${d}/resolui-motion-sound`;
  const agents = [['Claude Code', brand('claudecode-color', 'claude-color'), clone('~/.claude/skills')], ['Codex', brand('codex-color', 'codex', 'openai'), clone('~/.agents/skills')], ['Antigravity', brand('antigravity-color'), clone('~/.gemini/config/skills')], ['Cursor', brand('cursor'), clone('~/.cursor/skills')], ['Other', ic('boxes'), 'npx skills add Aymendjmax/Resol-ui-motion-sound-skill']];
  const feature = (f, i) => {
    const [, head, body] = f.match(/\*\*(.+?)\*\*\s*[—–:：-]*\s*(.+)$/);
    return `<div class="card glass">${ic(['clapperboard', 'message-circle', 'audio-waveform', 'ruler'][i])}<h3>${esc(head)}</h3><p>${esc(body.replace(/[`*]/g, ''))}</p></div>`;
  };
  const palettes = [['Soft gear', 'soft_gear', s.p1, 'cog'], ['Glass minimal', 'glass_minimal', s.p2, 'gem'], ['Playful pop', 'playful_pop', s.p3, 'party-popper'], ['Premium dark', 'premium_dark', s.p4, 'moon-star'], ['Mechanical tech', 'mechanical_tech', s.p5, 'wrench']];
  const steps = ['Interview', 'Analyze video', 'Event sheet', 'Render', 'Master', 'Verify'];
  return `<section class="hero"><h1>${u.title}</h1><p class="sub">${u.sub}</p><div class="row"><a class="btn pri" href="#install">${ic('download')}${u.get}</a><a class="btn" href="#demo">${ic('play')}${s.h_hear}</a></div>
<div class="stats glass" dir="ltr"><div><b>110</b><span>sound events</span></div><div><b>-16.5</b><span>LUFS</span></div><div><b>0</b><span>samples</span></div></div></section>
<section id="install"><h2>${u.install}</h2><div class="tabs" role="tablist">${agents.map((a, i) => `<button type="button" role="tab" data-agent="${i}" aria-selected="${!i}">${a[1]}${a[0]}</button>`).join('')}</div>${agents.map((a, i) => `<div class="pane"${i ? ' hidden' : ''}>${codeBlock(a[2], 'bash', u.copy)}</div>`).join('')}</section>
<section id="demo"><h2>${s.h_hear}</h2><div class="player glass"><div class="seg" dir="${l === 'ar' ? 'rtl' : 'ltr'}"><i></i><button type="button" data-sound="0" aria-pressed="false">${ic('volume-x')}${s.before}</button><button type="button" data-sound="1" aria-pressed="true">${ic('volume-2')}${s.after}</button></div>
<div class="screen" dir="ltr"><video playsinline preload="metadata" src="${rel}assets/demo.mp4"></video><img class="poster" src="${rel}assets/poster.jpg" alt=""><button class="big" type="button" aria-label="${u.play}">${ic('play')}</button>
<div class="controls"><button class="toggle" type="button" aria-label="${u.play}"><span class="p">${ic('play')}</span><span class="q">${ic('pause')}</span></button><input class="seek" type="range" min="0" max="1000" value="0" aria-label="Seek"><output>0:00 / 0:17</output><button class="full" type="button" aria-label="Fullscreen">${ic('maximize')}</button></div></div></div></section>
<section><h2>${s.h_how}</h2><div class="grid two">${[s.f1, s.f2, s.f3, s.f4].map((f, i) => feature(f.replace(EMOJI, ''), i)).join('')}</div>
<div class="steps">${steps.map((n, i) => `<details class="glass" name="step"${i ? '' : ' open'}><summary><b>${i + 1}</b><span dir="ltr">${n}</span>${ic('chevron-down')}</summary><p>${u['s' + (i + 1)]}</p></details>`).join('')}</div></section>
<section><h2>${s.h_pal.replace(EMOJI, '')}</h2><div class="grid">${palettes.map(([n, id, d, icon]) => `<div class="card glass pal ${id}">${ic(icon)}<h3 dir="ltr">${n}</h3><p>${esc(d.replace(/`/g, ''))}</p></div>`).join('')}</div></section>`;
}

/* ---------- write ---------- */
fs.rmSync(OUT, { recursive: true, force: true });
for (const [l] of langs) {
  const u = UI[l], depth = l === 'ar' ? 0 : 1;
  const rel = '../'.repeat(depth);
  write(`${prefix(l)}index.html`, shell({ l, rel, route: '', heading: u.title, main: home(l, rel) }));
  for (const [slug, file] of PAGES) {
    const r = '../'.repeat(depth + 2), [src, content] = source(slug, file, l), doc = render(slug, src, r, l);
    const nav = GROUPS.map(([g, items]) => `<div class="group"><h4>${u[g]}</h4>${items.map(([s]) => `<a href="${r}${prefix(l)}docs/${s}/"${s === slug ? ' aria-current="page"' : ''}>${title(s, l)}</a>`).join('')}</div>`).join('');
    const notice = content !== l && slug !== 'guide' ? `<p class="notice">${u.pending}</p>` : '';
    const main = `<div class="docs"><details class="side glass" open><summary>${ic('list')}${title(slug, l)}</summary><nav>${nav}</nav></details>
<article class="glass"><button class="copymd" type="button">${ic('copy')}<span>${u.copymd}</span></button>${notice}<div class="md" lang="${content}" dir="${content === 'ar' ? 'rtl' : 'ltr'}">${oneH1(doc.html, title(slug, l))}</div><textarea class="raw" hidden>${esc(doc.raw)}</textarea></article></div>`;
    write(`${prefix(l)}docs/${slug}/index.html`, shell({ l, rel: r, route: `docs/${slug}/`, heading: title(slug, l), main, mermaid: doc.mermaid, desc: summary(doc.html) }));
  }
}
const FONTS = [['sora', 'latin'], ['sora', 'latin-ext'], ['ibm-plex-sans-arabic', 'arabic']];
let faces = '';
for (const [f, set] of FONTS) for (const w of [400, 600, 700]) {
  const n = `${f}-${set}-${w}-normal.woff2`;
  copy(path.join(NM, `@fontsource/${f}/files/${n}`), `assets/fonts/${n}`);
  const range = set === 'arabic' ? 'U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F' : set === 'latin' ? 'U+0000-00FF,U+2000-206F,U+2190-21FF,U+2212' : 'U+0100-02AF,U+1E00-1EFF';
  faces += `@font-face{font-family:${f === 'sora' ? 'Sora' : "'Plex Arabic'"};font-weight:${w};font-display:swap;src:url(fonts/${n}) format('woff2');unicode-range:${range}}\n`;
}
write('assets/app.css', faces + fs.readFileSync(path.join(HERE, 'app.css'), 'utf8'));
copy(path.join(HERE, 'app.js'), 'assets/app.js');
copy(path.join(ROOT, 'examples/clyro/result_v2_with_sound.mp4'), 'assets/demo.mp4');
copy(path.join(ROOT, 'assets/media/poster-video.jpg'), 'assets/poster.jpg');
copy(path.join(ROOT, 'assets/brand/resolui-icon-dark.svg'), 'assets/icon.svg');
for (const k of ['dark', 'light']) copy(path.join(ROOT, `assets/brand/resolui-logo-${k}.svg`), `assets/logo-${k}.svg`);
/* ---------- Cloudflare Pages ---------- */
// Without a 404.html, Pages serves the home page for every unknown URL.
const nf = `<section class="hero"><h1>404</h1><div class="row"><a class="btn pri" href="/">Resolui</a></div></section>`;
write('404.html', shell({ l: 'ar', rel: '/', route: '', heading: '404', main: nf }).replace(/<link rel="(canonical|alternate)"[^>]*>|<script type="application\/ld\+json">.*?<\/script>/g, '').replace('<head>', '<head><meta name="robots" content="noindex">'));
write('_headers', `/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable
`);
write('_redirects', `/og.png ${COVER} 302\n`);   // links shared before the cover moved
const urls = langs.flatMap(([l]) => ['', ...PAGES.map(([s]) => `docs/${s}/`)].map(r => `${SITE}/${prefix(l)}${r}`));
write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls.map(u => `<url><loc>${u}</loc></url>`).join('')}</urlset>\n`);
write('robots.txt', `User-agent: *\nAllow: /\nSitemap: ${SITE}/sitemap.xml\n`);
console.log('built', langs.length * (PAGES.length + 1), 'pages');
