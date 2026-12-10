from pathlib import Path
import html, json
ROOT=Path(__file__).resolve().parents[1]
H=html.escape
DATA=json.loads((ROOT/'tools'/'content.json').read_text())
LANGS=('zh-hk','en')
UI={
'zh-hk':{'name':'科學圖譜','tag':'理解日常生活背後的科學','intro':'以香港為起點，透過科學原理、圖解與互動工具探索環境。','env':'環境科學','food':'食品科學 · 規劃中','home':'首頁','search':'搜尋主題或術語','topics':'探索知識','featured':'科學知識條目','tool':'科學工具箱','about':'關於本網站','draft':'V0.3.1 · 示範內容，待人工審核','refs':'參考資料','related':'相關主題','toc':'文章目錄','note':'獨立科學教育項目，非政府官方網站。內容只供教育用途，不作工程設計或合規判定。','empty':'沒有符合的主題。','diagram':'科學圖解','back':'返回知識庫','review':'資料來源已選取；尚未經獨立專業審核。','toolintro':'以質量守恆為基礎，比較入口及出口污染負荷。','in':'入口濃度 (mg/L)','out':'出口濃度 (mg/L)','qin':'入口流量 (m³/h)','qout':'出口流量 (m³/h)','eff':'質量去除效率','invalid':'請輸入有限非負數值，入口濃度及流量必須大於零。','limit':'假設同一污染物、相同採樣基準及穩態；未計其他進出流。負值代表出口負荷增加。','reset':'重設','flow':'工藝流程','more':'閱讀文章','soon':'未有條目，將來擴充','version':'內容版本 0.3.1'},
'en':{'name':'Science Atlas','tag':'Understand the science behind everyday life','intro':'Explore environmental science through clear explanations, diagrams and interactive tools, with Hong Kong as our starting point.','env':'Environmental science','food':'Food science · planned','home':'Home','search':'Search topics or terminology','topics':'Browse disciplines','featured':'Science topics','tool':'Science toolbox','about':'About','draft':'V0.3.1 · Prototype content, pending human review','refs':'References','related':'Related topics','toc':'On this page','note':'Independent educational project, not an official government website. For learning only, not engineering design or compliance decisions.','empty':'No matching topics.','diagram':'Scientific illustration','back':'Back to knowledge base','review':'Sources selected; independent expert review is pending.','toolintro':'Compare inlet and outlet pollutant loads using mass balance.','in':'Inlet concentration (mg/L)','out':'Outlet concentration (mg/L)','qin':'Inlet flow (m³/h)','qout':'Outlet flow (m³/h)','eff':'Mass removal efficiency','invalid':'Enter finite non-negative values. Inlet concentration and flow must be positive.','limit':'Assumes the same pollutant, comparable sampling basis and steady state; other streams are excluded. A negative result means outlet load increased.','reset':'Reset','flow':'Treatment process','more':'Read article','soon':'No articles yet','version':'Content version 0.3.1'}}
CATS=[('air','空氣污染','Air pollution','≈'),('water','水及污水處理','Water & wastewater','◉'),('waste','固體廢物','Solid waste','♻'),('noise','噪音污染','Noise pollution','≋'),('soil','土壤污染','Soil contamination','▧'),('chem','環境化學及毒理學','Environmental chemistry & toxicology','⊕'),('monitor','環境監測','Environmental monitoring','▥'),('law','環境法例及風險','Environmental law & risk','§')]
def write(path, s):
 p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def layout(lang,route,title,body,depth=1):
 u=UI[lang]; other='en' if lang=='zh-hk' else 'zh-hk'; up='../'*depth; home=up+lang+'/'; alt=up+other+'/'+route; asset=up+'assets/'
 return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{H(u['intro'])}"><meta name="color-scheme" content="light"><title>{H(title)} | Science Atlas</title><link rel="alternate" hreflang="{other}" href="{alt}"><link rel="stylesheet" href="{asset}style.css?v=0.3.1"><script defer src="{asset}app.js?v=0.3.1"></script></head><body><a class="skip" href="#main">Skip to content</a><header><div class="bar"><a class="brand" href="{home}"><span class="mark">✳</span><span>SCIENCE ATLAS<small>科學圖譜</small></span></a><nav><a href="{home}#topics">{u['env']}</a><a href="{home}toolbox/">{u['tool']}</a><a href="{home}#about">{u['about']}</a></nav><a class="language" href="{alt}" lang="{other}">{'English' if lang=='zh-hk' else '繁體中文'}</a></div></header><main id="main">{body}</main><footer><div><strong>Science Atlas · {u['version']}</strong><p>{u['note']}</p></div><span>{u['draft']}</span></footer></body></html>'''
def standards_table(t):
 q=t.get('table')
 if not q:return ''
 headers=''.join(f'<th scope="col">{H(v)}</th>' for v in q['headers'])
 rows=''.join('<tr>'+''.join(f'<th scope="row">{H(v)}</th>' if i==0 else f'<td>{H(v)}</td>' for i,v in enumerate(r))+'</tr>' for r in q['rows'])
 return f'<section id="comparison"><h2>{H(q["title"])}</h2><div class="table-scroll" tabindex="0" role="region" aria-label="{H(q["title"])}"><table class="standards"><thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table></div><p class="muted">{H(q["note"])}</p></section>'
def svg(lang,kind):
 a=next((a for a in DATA if a['id']==kind),None)
 if a and a[lang].get('diagram'):
  d=a[lang]['diagram']; s='<svg viewBox="0 0 620 190" role="img" xmlns="http://www.w3.org/2000/svg"><title>'+H(' → '.join(d))+'</title>'
  for i,v in enumerate(d):
   x=12+i*205
   s+=f'<rect x="{x}" y="48" width="185" height="84" rx="10" fill="#e3efed" stroke="#527e79"/><text x="{x+92}" y="76" text-anchor="middle" font-size="15">{i+1}</text><text x="{x+92}" y="106" text-anchor="middle" font-size="13">{H(v)}</text>'
   if i<2:s+=f'<path d="M{x+185} 90 h18 l-7 -5 m7 5 l-7 5" fill="none" stroke="#416b70" stroke-width="2"/>'
  return s+'</svg>'
 z=lang=='zh-hk'; label=lambda a,b:a if z else b
 head='<svg viewBox="0 0 620 320" role="img" xmlns="http://www.w3.org/2000/svg"><title>'+label('概念圖解','Conceptual diagram')+'</title><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="#416b70"/></marker></defs>'
 def txt(x,y,s):return f'<text x="{x}" y="{y}" text-anchor="middle" font-size="14">{H(s)}</text>'
 def line(x,y,X,Y):return f'<path class="flowline" d="M{x} {y} L{X} {Y}" fill="none" stroke="#416b70" stroke-width="3" marker-end="url(#arrow)"/>'
 if kind=='wet-scrubber':
  s='<rect x="218" y="32" width="184" height="252" rx="20" fill="#e3efed" stroke="#315e64" stroke-width="3"/><rect x="229" y="53" width="162" height="18" fill="#b1c5c6"/><rect x="229" y="136" width="162" height="80" fill="#c9dbd7" stroke="#527e79"/><path d="M229 249 Q269 241 310 249 T391 249 V273 H229Z" fill="#79b9cd"/>'
  for i in range(5):
   x=245+i*32;s+=f'<path d="M{x} 100 l-7 8 h14Z" fill="#378eb0"/>'
   for y in (116,127,224,235):s+=f'<circle class="drop" cx="{x}" cy="{y}" r="3" fill="#378eb0"/>'
  for i in range(4):
   for j in range(6):s+=f'<rect x="{235+j*26}" y="{141+i*18}" width="15" height="8" rx="2" transform="rotate({(-1)**(i+j)*25} {242+j*26} {145+i*18})" fill="none" stroke="#527e79"/>'
  s+=line(70,228,270,228)+line(310,225,310,191)+line(310,137,310,79)+line(310,52,310,10)+line(490,99,232,99)+'<path d="M402 262 H493 V99" fill="none" stroke="#378eb0" stroke-width="3"/><circle cx="493" cy="218" r="15" fill="#fff" stroke="#378eb0"/><path d="M486 209 L501 218 L486 227Z" fill="#378eb0"/>'+line(310,284,310,313)
  s+=txt(107,209,label('污染氣體','Inlet gas'))+txt(393,20,label('處理後氣體','Outlet gas'))+txt(490,83,label('噴淋液','Spray liquid'))+txt(143,154,label('填料層','Packing'))+txt(145,67,label('除霧器','Mist eliminator'))+txt(536,220,label('循環泵','Pump'))+txt(399,306,label('排污液','Blowdown'))
 elif kind=='sewage-treatment':
  s=''; labels=[label('隔篩除砂','Screen & grit'),label('初級沉澱','Primary settling'),label('生物曝氣','Aeration'),label('二級沉澱','Final settling'),label('消毒（如適用）','Disinfection'),label('排放／回用','Discharge / reuse')]; coords=[(15,28),(220,28),(425,28),(425,166),(220,166),(15,166)]
  for i,(x,y) in enumerate(coords):
   s+=f'<rect x="{x}" y="{y}" width="180" height="90" rx="9" fill="#e9f2f0" stroke="#5b8883"/><rect x="{x+12}" y="{y+30}" width="156" height="44" rx="4" fill="{["#b6a28b","#a9bbb0","#82b8c7","#8cbdc9","#a6cce0","#b4dce4"][i]}"/>'+txt(x+90,y+21,labels[i])
   if i==0:
    for j in range(7):s+=f'<path d="M{x+30+j*18} {y+30} v44" stroke="#5d716c" stroke-width="3"/>'
   if i in (1,3):s+=f'<path d="M{x+12} {y+66} L{x+90} {y+82} L{x+168} {y+66}Z" fill="#90795e"/>'
   if i==2:
    for j in range(10):s+=f'<circle class="drop" cx="{x+20+j*15}" cy="{y+44+(j%3)*10}" r="4" fill="#e7f8fb"/>'
  s+=line(195,73,220,73)+line(400,73,425,73)+line(515,118,515,166)+line(425,211,400,211)+line(220,211,195,211)
  s+='<path d="M590 256 V286 H610 V143 H570 V118" fill="none" stroke="#8a6b47" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#arrow)"/>'+txt(470,305,label('回流活性污泥','Return activated sludge'))+'<path d="M310 118 V143 H204 V275 H280 M515 256 V275 H340" fill="none" stroke="#8a6b47" stroke-dasharray="5 4"/><rect x="280" y="262" width="60" height="29" rx="4" fill="#e4d8c6"/>'+txt(310,281,label('污泥','Sludge'))
 else:
  s='<path d="M65 28 V265 H595" stroke="#47656b" stroke-width="2" fill="none"/>'
  for y in [75,130,185,240]:s+=f'<path d="M65 {y} H595" stroke="#d8e4e2" stroke-dasharray="4 5"/>'
  s+='<path d="M65 62 C180 95 240 148 355 177 S510 201 595 212" fill="none" stroke="#287f9d" stroke-width="4"/><path d="M65 62 H595 V212" fill="none" stroke="#8b9c9e" stroke-dasharray="5 5"/>'+txt(32,40,'DO')+txt(82,285,'0')+txt(585,285,'5')+txt(320,310,label('培養時間（日）','Incubation time (days)'))+txt(350,49,label('初始溶氧','Initial DO'))+txt(375,200,label('溶氧下降','Oxygen depletion'))
 return (head+s+'</svg>').replace('id="arrow"',f'id="arrow-{kind}"').replace('url(#arrow)',f'url(#arrow-{kind})')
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
  cards+=f'<article class="topic-card" data-search="{H(keywords,quote=True)}" data-cat="{a["cat"]}" data-group-card="{H(a.get("group",""))}"><div class="mini">{svg(lang,a["id"])}</div><div class="card-body"><span class="eyebrow">{cat[1 if z else 2]}</span><h3><a href="{link}">{H(t["title"])}</a></h3><p>{H(t["summary"])}</p><a class="read" href="{link}">{u["more"]} →</a></div></article>'
 cats=''.join(f'<a class="category" data-filter="{c[0]}" href="?category={c[0]}#featured"><b>{c[3]}</b><span>{c[1 if z else 2]}</span><small>{sum(a["cat"]==c[0] for a in DATA)} {"篇" if z else "topics"}</small></a>' for c in CATS)
 body=f'<section class="hero"><div class="eyebrow">HONG KONG · APPLIED SCIENCE</div><h1>{u["tag"]}</h1><p>{u["intro"]}</p><label class="search"><span>⌕</span><input id="search" type="search" enterkeyhint="search" placeholder="{u["search"]}" aria-label="{u["search"]}"></label><div class="status">{u["draft"]}</div></section><section id="topics"><div class="section-head"><h2>{u["topics"]}</h2><button id="all" class="plain" type="button">{"全部主題" if z else "All topics"}</button></div><div class="categories">{cats}</div></section><section id="featured">{result_bar(z)}<div class="topics">{cards}</div><p id="empty" hidden>{u["empty"]}</p></section><section class="banner"><div><div class="eyebrow">SCIENCE TOOLBOX</div><h2>{u["tool"]}</h2><p>{u["toolintro"]}</p></div><a class="primary" href="toolbox/">{"開啟計算器" if z else "Open calculator"} →</a></section><section id="about"><h2>{u["about"]}</h2><p>{u["note"]}</p><p>{u["review"]}</p><div class="status">{u["food"]}</div></section>'
 write(f'{lang}/index.html',layout(lang,'',u['name'],body))
 for a in DATA:
  t=a[lang]; path='environment/'+a['id']+'/'; toc=''.join(f'<a href="#s{i}">{H(x[0])}</a>' for i,x in enumerate(t['sections'])); sections=''
  for i,(heading,para) in enumerate(t['sections']):sections+=f'<section id="s{i}"><h2>{H(heading)}</h2><p>{H(para)}</p></section>'+ (standards_table(t) if i==1 else '')
  refs=''.join(f'<li><a href="{H(r[1],quote=True)}">{H(r[0])}</a></li>' for r in a['refs']); related=''.join(f'<li><a href="../{b["id"]}/">{H(b[lang]["title"])}</a></li>' for b in DATA if b!=a)
  diagram=f'<figure>{svg(lang,a["id"])}<figcaption>{H(t["caption"])}</figcaption><button class="plain animate" type="button" aria-pressed="false">{"播放／暫停動畫" if z else "Play / pause animation"}</button></figure>'
  if t.get('diagram'):
   diagram=f'<figure>{svg(lang,a["id"])}<figcaption>{H(t["caption"])}</figcaption></figure>'
  if a['id']=='sewage-treatment' or a['id']=='wet-scrubber':
   steps=t['steps']; diagram+='<div class="steps" data-steps><div class="step-buttons">'+''.join(f'<button type="button" data-step="{i}" aria-pressed="{str(i==0).lower()}">{H(s[0])}</button>' for i,s in enumerate(steps))+'</div>'+''.join(f'<p data-panel="{i}" {"hidden" if i else ""}>{H(s[1])}</p>' for i,s in enumerate(steps))+'</div>'
  body=f'<div class="article-grid"><aside><a href="../../">← {u["back"]}</a><strong>{u["toc"]}</strong><a href="#diagram">{u["diagram"]}</a>{toc}<a href="#references">{u["refs"]}</a></aside><article class="article"><div class="eyebrow">{u["env"]} / {a["cat"].upper()}</div><h1>{H(t["title"])}</h1><p class="lead">{H(t["summary"])}</p><div class="status">{u["draft"]}</div><section id="diagram"><h2>{u["diagram"]}</h2>{diagram}</section>{sections}<section id="references"><h2>{u["refs"]}</h2><ol>{refs}</ol><p class="muted">{u["review"]} · 2026-12-10</p></section><section><h2>{u["related"]}</h2><ul>{related}<li><a href="../../toolbox/">{u["tool"]}</a></li></ul></section></article></div>'
  write(f'{lang}/{path}index.html',layout(lang,path,t['title'],body,3))
 inputs=''.join(f'<label>{u[k]}<input id="{k}" type="number" step="any" min="0" value="{v}" required></label>' for k,v in [('in',250),('out',50),('qin',100),('qout',100)])
 body=f'<article class="article tool-page"><div class="eyebrow">SCIENCE TOOLBOX</div><h1>{u["tool"]}</h1><p class="lead">{u["toolintro"]}</p><form id="calc" data-invalid="{H(u["invalid"],quote=True)}"><div class="input-grid">{inputs}</div><div class="result"><span>{u["eff"]}</span><output id="eff" aria-live="polite">80.0%</output><p id="error" role="alert"></p></div><p class="formula">η = [1 − (Qout × Cout)/(Qin × Cin)] × 100%</p><p>{u["limit"]}</p><button class="plain" type="reset">{u["reset"]}</button></form></article>'
 write(f'{lang}/toolbox/index.html',layout(lang,'toolbox/',u['tool'],body,2))
write('index.html','<!doctype html><html lang="zh-HK"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=zh-hk/"><title>Science Atlas</title><a href="zh-hk/">繁體中文</a> · <a href="en/">English</a></html>')
