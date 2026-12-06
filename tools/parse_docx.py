import zipfile,re,json,html,sys
z=zipfile.ZipFile(sys.argv[1])
x=z.read('word/document.xml').decode('utf8')
paras=re.findall(r'<w:p[ >].*?</w:p>',x,re.S)
qs=[];cur=None;bad=[]
for p in paras:
    t=html.unescape(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',p))).strip()
    if not t: continue
    m=re.match(r'^(\d+)\s*[.)]\s*(.*)$',t)
    if m and '<w:numPr>' not in p:
        cur={'n':int(m.group(1)),'q':m.group(2).strip(),'o':[],'a':[]}; qs.append(cur); continue
    if cur is None: continue
    if '<w:numPr>' in p or True:
        c=t.endswith('*')
        if c: cur['a'].append(len(cur['o'])); t=t.rstrip('*').strip()
        cur['o'].append(t)
for q in qs:
    if len(q['a'])!=1 or len(q['o'])<2: bad.append((q['n'],len(q['o']),q['a']))
nums=[q['n'] for q in qs]
print(len(qs),'bad',bad[:30],len(bad))
print('missing',sorted(set(range(1,max(nums)+1))-set(nums)),'dups',[n for n in set(nums) if nums.count(n)>1])
json.dump(qs,open(sys.argv[2],'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
