from pathlib import Path
import html, json
ROOT=Path(__file__).resolve().parents[1]
H=html.escape
DATA=json.loads((ROOT/'tools'/'content.json').read_text())
LANGS=('zh-hk','en')
UI={
'zh-hk':{'name':'科學圖譜','tag':'理解日常生活背後的科學','intro':'以香港為起點，透過科學原理、圖解與互動工具探索環境。','env':'環境科學','food':'食品科學 · 規劃中','home':'首頁','search':'搜尋主題或術語','topics':'探索知識','featured':'科學知識條目','tool':'科學工具箱','about':'關於本網站','draft':'V0.4.1 · 科學教育資料，尚待專業審核','refs':'參考資料','related':'相關主題','toc':'文章目錄','note':'本網站為獨立科學教育項目，並非政府官方網站。內容只供學習及參考，不應用作工程設計或合規判定。','empty':'沒有符合的主題。','diagram':'科學圖解','back':'返回知識庫','review':'本文已附參考資料，內容尚待獨立專業審核。','toolintro':'根據質量守恆原理，比較處理系統入口及出口的污染物質量負荷。','in':'入口濃度 (mg/L)','out':'出口濃度 (mg/L)','qin':'入口流量 (m³/h)','qout':'出口流量 (m³/h)','eff':'質量去除效率','invalid':'請輸入有限非負數值，入口濃度及流量必須大於零。','limit':'假設入口與出口為同一污染物，採樣基準一致，系統處於穩定狀態，且不計其他進出流。負值代表出口污染物負荷增加。','reset':'重設','flow':'工藝流程','more':'閱讀文章','soon':'未有條目，將來擴充','version':'內容版本 0.4.1'},
'en':{'name':'Science Atlas','tag':'Understand the science behind everyday life','intro':'Explore environmental science through clear explanations, diagrams and interactive tools, with Hong Kong as our starting point.','env':'Environmental science','food':'Food science · planned','home':'Home','search':'Search topics or terminology','topics':'Browse disciplines','featured':'Science topics','tool':'Science toolbox','about':'About','draft':'V0.4.1 · Prototype content, pending human review','refs':'References','related':'Related topics','toc':'On this page','note':'Independent educational project, not an official government website. For learning only, not engineering design or compliance decisions.','empty':'No matching topics.','diagram':'Scientific illustration','back':'Back to knowledge base','review':'Sources selected; independent expert review is pending.','toolintro':'Compare inlet and outlet pollutant loads using mass balance.','in':'Inlet concentration (mg/L)','out':'Outlet concentration (mg/L)','qin':'Inlet flow (m³/h)','qout':'Outlet flow (m³/h)','eff':'Mass removal efficiency','invalid':'Enter finite non-negative values. Inlet concentration and flow must be positive.','limit':'Assumes the same pollutant, comparable sampling basis and steady state; other streams are excluded. A negative result means outlet load increased.','reset':'Reset','flow':'Treatment process','more':'Read article','soon':'No articles yet','version':'Content version 0.4.1'}}
CATS=[('air','空氣污染','Air pollution','≈'),('water','水及污水處理','Water & wastewater','◉'),('waste','固體廢物','Solid waste','♻'),('noise','噪音污染','Noise pollution','≋'),('soil','土壤污染','Soil contamination','▧'),('chem','環境化學及毒理學','Environmental chemistry & toxicology','⊕'),('monitor','環境監測','Environmental monitoring','▥'),('law','環境法例及風險','Environmental law & risk','§')]
def write(path, s):
 p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def layout(lang,route,title,body,depth=1):
 u=UI[lang]; other='en' if lang=='zh-hk' else 'zh-hk'; up='../'*depth; home=up+lang+'/'; alt=up+other+'/'+route; asset=up+'assets/'
 return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{H(u['intro'])}"><meta name="color-scheme" content="light"><title>{H(title)} | Science Atlas</title><link rel="alternate" hreflang="{other}" href="{alt}"><link rel="stylesheet" href="{asset}style.css?v=0.4.1"><script defer src="{asset}app.js?v=0.4.1"></script></head><body><a class="skip" href="#main">Skip to content</a><header><div class="bar"><a class="brand" href="{home}"><span class="mark">SA</span><span>SCIENCE ATLAS<small>科學圖譜 / FIELD REFERENCE</small></span></a><nav><a href="{home}#topics">{u['env']}</a><a href="{home}toolbox/">{u['tool']}</a><a href="{home}#about">{u['about']}</a></nav><a class="language" href="{alt}" lang="{other}">{'English' if lang=='zh-hk' else '繁體中文'}</a></div></header><main id="main">{body}</main><footer><div><strong>Science Atlas · {u['version']}</strong><p>{u['note']}</p></div><span>{u['draft']}</span></footer></body></html>'''
def unit_cell(v):
 import re
 if v=='—':return v
 m=re.match(r'^(.*?)(\s*\([^)]*\))?$',v)
 n=m.group(1).strip(); ex=m.group(2) or ''
 u=re.search(r'\s+(mg/m³|ppm|ppb|µg/m³)$',n)
 unit=u.group(1) if u else 'µg/m³'
 if u:n=n[:u.start()]
 return H(n)+' <span class="unit">'+H(unit)+'</span>'+('<span class="exceed">'+H(ex.strip())+'</span>' if ex else '')
def standards_table(t):
 q=t.get('table')
 if not q:return ''
 headers=''.join(f'<th scope="col">{H(v)}</th>' for v in q['headers'])
 rows=''.join('<tr>'+''.join(f'<th scope="row">{H(v)}</th>' if i==0 else f'<td>{H(v) if i==1 else unit_cell(v)}</td>' for i,v in enumerate(r))+'</tr>' for r in q['rows'])
 mobile=''
 for i,r in enumerate(q['rows']):
  title=H(r[0]+' · '+r[1])
  cells=''.join(f'<tr><th scope="row">{H(q["headers"][j+2])}</th><td>{unit_cell(v)}</td></tr>' for j,v in enumerate(r[2:]))
  opened=' open' if i==0 else ''
  mobile+=f'<details class="metric"{opened}><summary>{title}</summary><table aria-label="{title}"><tbody>{cells}</tbody></table></details>'
 return f'<section id="comparison"><h2>{H(q["title"])}</h2><div class="table-scroll" tabindex="0" role="region" aria-label="{H(q["title"])}"><table class="standards"><thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table></div><div class="standards-mobile">{mobile}</div><p class="standards-note">{H(q["note"])}</p></section>'
def svg(lang,kind):
 return (ROOT/'assets'/'figures'/lang/(kind+'.svg')).read_text(encoding='utf-8')
def result_bar(z):
 names=[('', '全部空氣主題' if z else 'All air topics'),('basics','基礎及大氣化學' if z else 'Fundamentals & chemistry'),('monitor','監測及健康指數' if z else 'Monitoring & health index'),('control','污染控制設備' if z else 'Pollution control'),('indoor','室內空氣質素' if z else 'Indoor air quality'),('standards','標準及法例' if z else 'Standards & law')]
 buttons=''.join(f'<button type="button" class="plain" data-group="{k}" aria-pressed="{str(not k).lower()}">{H(n)}</button>' for k,n in names)
 title='科學知識條目' if z else 'Science topics'
 count=f'全部 {len(DATA)} 篇文章' if z else f'All {len(DATA)} topics'
 back='↑ 返回分類' if z else '↑ Back to categories'
 clear='清除篩選' if z else 'Clear filters'
 label='空氣科學子分類' if z else 'Air science subcategories'
 return f'<div class="results-head"><h2 id="results-title" tabindex="-1">{title}</h2><p id="result-status" role="status" aria-live="polite">{count}</p><div class="result-actions"><a class="plain" href="#topics">{back}</a><button type="button" class="plain" id="clear-results" hidden>{clear}</button></div></div><div id="air-groups" class="air-groups" hidden aria-label="{label}">{buttons}</div>'
for lang in LANGS:
 u=UI[lang]; z=lang=='zh-hk'; idx=[]
 cards=''
 for a in DATA:
  t=a[lang]; link='environment/'+a['id']+'/'; cat=next(c for c in CATS if c[0]==a['cat']); keywords=' '.join([a['id'],a['zh-hk']['title'],a['en']['title'],a.get('keywords','')]); idx.append(a['id'])
  cards+=f'<article class="topic-card" data-search="{H(keywords,quote=True)}" data-cat="{a["cat"]}" data-group-card="{H(a.get("group",""))}"><div class="mini"><img src="../assets/figures/{lang}/{a["id"]}.svg" loading="lazy" width="720" height="450" alt=""></div><div class="card-body"><span class="eyebrow">{cat[1 if z else 2]}</span><h3><a href="{link}">{H(t["title"])}</a></h3><p>{H(t["summary"])}</p><a class="read" href="{link}">{u["more"]} →</a></div></article>'
 cats=''.join(f'<a class="category" data-filter="{c[0]}" href="?category={c[0]}#featured"><b>{CATS.index(c)+1:02d}</b><span>{c[1 if z else 2]}</span><small>{sum(a["cat"]==c[0] for a in DATA)} {"篇" if z else "topics"}</small></a>' for c in CATS)
 body=f'<section class="hero"><div class="eyebrow">HONG KONG · APPLIED SCIENCE</div><h1>{u["tag"]}</h1><p>{u["intro"]}</p><label class="search"><span>⌕</span><input id="search" type="search" enterkeyhint="search" placeholder="{u["search"]}" aria-label="{u["search"]}"></label><div class="status">{u["draft"]}</div></section><section id="topics"><div class="section-head"><h2>{u["topics"]}</h2><button id="all" class="plain" type="button">{"全部主題" if z else "All topics"}</button></div><div class="categories">{cats}</div></section><section id="featured">{result_bar(z)}<div class="topics">{cards}</div><p id="empty" hidden>{u["empty"]}</p></section><section class="banner"><div><div class="eyebrow">SCIENCE TOOLBOX</div><h2>{u["tool"]}</h2><p>{u["toolintro"]}</p></div><a class="primary" href="toolbox/">{"開啟計算器" if z else "Open calculator"} →</a></section><section id="about"><h2>{u["about"]}</h2><p>{u["note"]}</p><p>{u["review"]}</p><div class="status">{u["food"]}</div></section>'
 write(f'{lang}/index.html',layout(lang,'',u['name'],body))
 for a in DATA:
  t=a[lang]; path='environment/'+a['id']+'/'; toc=''.join(f'<a href="#s{i}">{H(x[0])}</a>' for i,x in enumerate(t['sections'])); sections=''
  for i,(heading,para) in enumerate(t['sections']):sections+=f'<section id="s{i}"><h2>{H(heading)}</h2><p>{H(para)}</p></section>'+ (standards_table(t) if i==1 else '')
  refs=''.join(f'<li><a href="{H(r[1],quote=True)}">{H(r[0])}</a></li>' for r in a['refs']); related=''.join(f'<li><a href="../{b["id"]}/">{H(b[lang]["title"])}</a></li>' for b in DATA if b!=a)
  diagram=f'<figure>{svg(lang,a["id"])}<figcaption>{H(t["caption"])}</figcaption><button class="plain animate" type="button" aria-pressed="false">{"播放／暫停動畫" if z else "Play / pause animation"}</button></figure>'
  if t.get('diagram'):
   diagram=f'<figure>{svg(lang,a["id"])}<figcaption>{H(t["caption"])}</figcaption></figure>'
  diagram=diagram.replace('<figure>',f'<figure><div class="figure-meta"><strong>FIG.</strong><a href="../../../assets/figures/{lang}/{a["id"]}.svg" target="_blank" rel="noopener">{"查看原圖" if z else "Open full-size figure"} ↗</a></div>',1)
  if a['id']=='sewage-treatment' or a['id']=='wet-scrubber':
   steps=t['steps']; diagram+='<div class="steps" data-steps><div class="step-buttons">'+''.join(f'<button type="button" data-step="{i}" aria-pressed="{str(i==0).lower()}">{H(s[0])}</button>' for i,s in enumerate(steps))+'</div>'+''.join(f'<p data-panel="{i}" {"hidden" if i else ""}>{H(s[1])}</p>' for i,s in enumerate(steps))+'</div>'
  body=f'<div class="article-grid"><aside><a href="../../">← {u["back"]}</a><strong>{u["toc"]}</strong><a href="#diagram">{u["diagram"]}</a>{toc}<a href="#references">{u["refs"]}</a></aside><article class="article"><div class="eyebrow">{u["env"]} / {a["cat"].upper()}</div><h1>{H(t["title"])}</h1><p class="lead">{H(t["summary"])}</p><div class="status">{u["draft"]}</div><section id="diagram"><h2>{u["diagram"]}</h2>{diagram}</section>{sections}<section id="references"><h2>{u["refs"]}</h2><ol>{refs}</ol><p class="muted">{u["review"]} · 2026-12-10</p></section><section><h2>{u["related"]}</h2><ul>{related}<li><a href="../../toolbox/">{u["tool"]}</a></li></ul></section></article></div>'
  write(f'{lang}/{path}index.html',layout(lang,path,t['title'],body,3))
 inputs=''.join(f'<label>{u[k]}<input id="{k}" type="number" step="any" min="0" value="{v}" required></label>' for k,v in [('in',250),('out',50),('qin',100),('qout',100)])
 body=f'<article class="article tool-page"><div class="eyebrow">SCIENCE TOOLBOX</div><h1>{u["tool"]}</h1><p class="lead">{u["toolintro"]}</p><form id="calc" data-invalid="{H(u["invalid"],quote=True)}"><div class="input-grid">{inputs}</div><div class="result"><span>{u["eff"]}</span><output id="eff" aria-live="polite">80.0%</output><p id="error" role="alert"></p></div><p class="formula">η = [1 − (Qout × Cout)/(Qin × Cin)] × 100%</p><p>{u["limit"]}</p><button class="plain" type="reset">{u["reset"]}</button></form></article>'
 write(f'{lang}/toolbox/index.html',layout(lang,'toolbox/',u['tool'],body,2))
write('index.html','<!doctype html><html lang="zh-HK"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=zh-hk/"><title>Science Atlas</title><a href="zh-hk/">繁體中文</a> · <a href="en/">English</a></html>')
