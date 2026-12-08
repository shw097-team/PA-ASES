from pathlib import Path
import csv,re,json,hashlib,collections,sys,posixpath
P=Path(__file__).resolve().parents[1]; B=P.parents[1]; R=P.parents[2]; E=P/'evidence'; G=P/'governance'; A=P/'acceptance'; SP=next((P/'openspec').rglob('spec.md')); CH=SP.parents[2]
def txt(p):return p.read_text(encoding='utf-8-sig')
def js(p):return json.loads(txt(p))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tsv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def rows(f):return [(x['path'],x['bytes'],x['sha256']) for x in f]
checks={}; fail=[]
def ck(k,v,detail=None):
 checks[k]={'ok':bool(v),'detail':detail}
 if not v:fail.append(k)
def same_tree(root,refs):
 return [path for path,n,h in refs if not (f:=root/path).is_file() or f.stat().st_size!=n or sha(f)!=h]
old=js(B/'governance/manifest.json'); failed_old=same_tree(B,rows(old['payload']+[old['report']]))+same_tree(R,rows(old['work_inventory_at_seal'])); ck('local.1 sealed members unchanged',not failed_old,failed_old)
lock=tsv(E/'source-lock.tsv'); bad=[x['id'] for x in lock if sha(R/x['path_relative_to_work_root'])!=x['sha256'] or int(x['lines'])!=len(txt(R/x['path_relative_to_work_root']).splitlines()) or (x['status']=='MATCH' and x['prior_sha256']!=x['sha256'])]; ck('original and audit input fingerprints',not bad and len(lock)==22,bad)
I=txt(B/'PA-ASES_AMBP_整合藍圖.md'); expected_units=set(re.findall(r'^\| (0[1-4]\.\d+) ',I,re.M)); packfiles=sorted((P/'blueprint').glob('0[1-4]-*.md'))
oldreq=(B/SP.relative_to(P)).read_text(encoding='utf-8'); newreq=txt(SP)
def reqs(s):
 return {x[0]:x[1] for x in re.findall(r'^### Requirement: (REQ-\d{3}) [^\n]+\n([\s\S]*?)(?=^### Requirement:|\Z)',s,re.M)}
req= reqs(newreq); before=reqs(oldreq); ck('27 original requirements and unchanged legacy clauses',len(req)==27 and list(req)==list(before) and all(req[x].startswith(y.rstrip()) for x,y in before.items()),list(req))
raw=js(E/'native-readback.json'); target=js(G/'target-snapshot.json'); native=js(E/'native-readback.json')['show']; native=json.loads(native['stdout']); tasks=txt(CH/'tasks.md')
sc=lambda s:re.findall(r'^#### Scenario: ([^\n]+)$',s,re.M)
native_names={d['requirement']['name']:[x['name'] for x in d['requirement']['scenarios']] for d in native['deltas']}; md_names={m[1]:sc(req[m[2]]) for m in re.finditer(r'^### Requirement: ((REQ-\d{3}) [^\n]+)$',newreq,re.M)}
ck('strict OpenSpec 2.0.0/readback same subject',all(raw[k]['exit']==0 for k in ('version','validate','show','status')) and raw['version']['stdout'].strip()=='2.0.0' and native['deltaCount']==27 and native_names==md_names and raw['subject_sha256']==sha(SP)==target['ordered_active_deltas'][0]['sha256'],{'native_delta':native['deltaCount'],'scenario_n':sum(map(len,md_names.values()))})
case=tsv(A/'cases.tsv'); oldcases=tsv(B/'acceptance/cases.tsv'); old_set={x['case_id'] for x in oldcases}; caseset={x['case_id'] for x in case}; ids=[x['case_id'] for x in case]
source4=next(x for x in lock if x['id']=='SRC04'); line_source=txt(R/source4['path_relative_to_work_root']).splitlines(); sections=[(739,768,'T'),(774,823,'P0-'),(829,840,'Q'),(841,852,'S')]; src_cases={}
for lo,hi,prefix in sections:
 for l in range(lo,hi+1):
  first=line_source[l-1].strip().split('|')[1].strip(); assert first.startswith(prefix),(l,first)
  src_cases['SRC04:'+('semantic:' if prefix=='S' else '')+first]=f'SRC04:L{l}'
cbody=txt(P/'blueprint/execution-cases.md'); printed=set(re.findall(r'^\| (SRC04:[\w:-]+) · ',cbody,re.M)); actual={x['case_id']:x['source'] for x in case if x['case_id'] in src_cases}
ck('104 independent raw source case IDs+line and rendered set; 290 total retained',len(src_cases)==104 and printed==set(src_cases) and actual==src_cases and old_set==caseset and len(ids)==len(caseset)==290,{'source_cases':len(src_cases),'printed':len(printed),'all':len(ids),'missing':sorted(old_set-caseset),'extra':sorted(caseset-old_set)})
oldlinks=tsv(B/'acceptance/links.tsv'); links=tsv(A/'links.tsv'); triple=lambda x:(x['case_id'],x['req'],x['outcome']); lset={triple(x) for x in links}
ck('links no dangling or lost historical pair',len(lset)==len(links) and {triple(x) for x in oldlinks}<=lset and all(cid in caseset and q in req for cid,q,o in lset) and all(x in lset for x in [('SRC04:T30','REQ-005','OUT04'),('SRC04:T30','REQ-015','OUT03')]),len(links))
ck('ten PB-N RB aliases + six check roles',len(tsv(A/'pb-negative-alias.tsv'))==10 and {x['required_check_name'] for x in tsv(A/'checkrun-contract.tsv')}=={'candidate-smoke','qualify-record','pa-ase/qualified','selection-benefit','quant-scope','semantic-scope'} and all(x['status']=='NOT_EXECUTED' for x in case),None)
slices=tsv(G/'slice-interfaces.tsv'); dag={x['slice']:[q for q in x['dependencies'].split(',') if q] for x in slices}; done=set()
while add:={k for k,v in dag.items() if k not in done and set(v)<=done}:done|=add
refs=[x for m in slices for x in m['observable_case_refs'].split(',') if x not in caseset]; ck('12 acyclic native slices and valid case refs',len(done)==12 and not refs and set(re.findall(r'^- \[ \] .*?(slice:S\d\d)',tasks,re.M))==done,{'nodes':len(done),'orphan_cases':refs})

pack='\n'.join(map(txt,packfiles)); text_units=lambda s:{a:b for a,b in re.findall(r'^## (0[1-4]\.\d+) [^\n]+\n([\s\S]*?)(?=^## |\Z)',s,re.M)}
required={
 '01.1':('同宿主','同版本','例外'),'01.2':('Owner','Verifier'),'01.3':('OUT01','OUT07'),'01.4':('PoC0','PoC1','PoC2'),'01.5':('DISCOVERY','COMPILE','REVISE'),'01.6':('GPT-6.2','模型'),'01.7':('NT$0','餘額'),'01.8':('核准','受控獨立'),
 '02.1':('observed','inferred','intended'),'02.2':('source_id','Grant'),'02.3':('Qualification','獨占'),'02.4':('content_sha256','軟刪除','限額','UTF-8','匯出'),'02.5':('NOT_MEASURED','日誌'),'02.6':('UNKNOWN','權威'),'02.7':('available_at','decision_time','walk-forward','部分成交','valid time','recorded time','schema migration','Q6'),'02.8':('supersedes','CR'),
 '03.1':('BDD','Refactor','A6','fitness function'),'03.2':('Portable Core','Qualification Runtime','Product Runtime'),'03.3':('PA-ASES Blueprint Compiler','FDE STACK','fde-deliver','SKILL.md'),'03.4':('GPT Work Cloud','Native Codex Cloud','卸載'),'03.5':('BMAD TEA','GSD Core','qa-only','OpenSpec','NautilusTrader','Neo4j'),'03.6':('SCHEMA_UNSUPPORTED','DIGEST_MISMATCH','NOT_APPLIED','postcondition_ref'),'03.7':('R0','R4','canary'),'03.8':('Quota','APPLIED','UNKNOWN'),'03.9':('ADR-01','ADR-05'),'03.10':('Kanban','delegate_task','Profile Team','L0','L8'),
 '04.1':('B3','B4','完整 PoC0','S12'),'04.2':('OC','EC','checkpoint'),'04.3':('SBT','IBT','PBT'),'04.4':('N01','N10','actual deny'),'04.5':('Product AI','運行可靠性','GACA'),'04.6':('FastAPI','SQLite','P0-47–50','PoC2','fresh repo'),'04.7':('BX01','BX10','vN+1'),'04.8':('D01','D18','ROLLBACK.md'),'04.9':('NOT_APPLIED','UNKNOWN','Revoke'),'04.10':('PREPARED_FOR_TARGET_PREFLIGHT','不開始 B3')}
def packissues(units):return [u for u,t in required.items() if any(x not in units.get(u,'') for x in t)]
units=text_units(pack); empty=[]
for u in units:
 mutant=units.copy(); mutant[u]=''; empty.append(u in packissues(mutant))
ck('36 unit exact set and minimum content invariants; 36 empties refused',len(units)==36 and set(units)==expected_units==set(required) and not packissues(units) and all(empty),{'empty_refused':sum(empty),'content_issues':packissues(units),'xref_mismatch':sorted(set(units)^expected_units)})

def guards(writers,current,arch,t,cids,statuses,text):
 return {k for k,v in {'WRITER_OR_CURRENT':len(writers)!=1 or bool(current) or bool(arch),'UNIMPLEMENTED_TASK_MARKED':bool(re.search(r'^- \[[xX]\]',t,re.M)), 'CASE_EXACT_ID':len(cids)!=len(set(cids)) or set(cids)!=old_set,'UNAUTHORIZED_CASE_STATUS':any(x!='NOT_EXECUTED' for x in statuses),'REQ_SET':set(reqs(text))!=set(before),'NEGATIVE_SCENARIO_REMOVED':any(k+' 拒絕或降級' not in sc(v) for k,v in reqs(text).items())}.items() if v}
writers=list((P/'openspec').rglob('spec.md')); current=list((P/'openspec/specs').rglob('*.md')); arch=list((P/'openspec/changes/archive').rglob('*.md')); status=[x['status'] for x in case]; base_guard=(writers,current,arch,tasks,ids,status,newreq); hits={}
for label,want,i,val in [('two writer','WRITER_OR_CURRENT',0,writers+writers),('fake current','WRITER_OR_CURRENT',1,[SP]),('fake archive','WRITER_OR_CURRENT',2,[SP]),('checked task','UNIMPLEMENTED_TASK_MARKED',3,tasks.replace('- [ ]','- [x]',1)),('drop P0-50','CASE_EXACT_ID',4,[x for x in ids if x!='SRC04:P0-50']),('repeat P0-50','CASE_EXACT_ID',4,ids+['SRC04:P0-50']),('empty case set','CASE_EXACT_ID',4,[]),('fake PASS','UNAUTHORIZED_CASE_STATUS',5,['PASS',*status[1:]])]:
 args=list(base_guard);args[i]=val;hits[label]=want in guards(*args)
for k in req:
 args=list(base_guard);args[-1]=re.sub(r'^#### Scenario: '+k+r' 拒絕或降級\n(?:(?!^###).*(?:\n|\Z))*','',newreq,count=1,flags=re.M); hits[k+' removed negative']='NEGATIVE_SCENARIO_REMOVED' in guards(*args)
ck('structural guards baseline and isolated in-memory mutants',not guards(*base_guard) and all(hits.values()) and target['state']=='PROPOSED' and target['approval'] is None and target['exact_set_freeze'] is None,{'negative_total':len(hits),'rejected':sum(hits.values()),'missed':[k for k,v in hits.items() if not v]})
projection=txt(P/'PA-ASES_AMBP_MASTER_單一版.md'); parts=re.findall(r'<!-- BEGIN read-only projection: ([^;]+); raw sha256=([0-9a-f]{64}) -->\n\n([\s\S]+?)\n<!-- END read-only projection -->',projection)
part_bad=[]
for rel,h,body in parts:
 f=P/rel; expected=txt(f)
 if f!=SP:
  expected=re.sub(r'(\]\()([^\s)]+)\)',lambda m:m[0] if re.match('^([a-z]+:|#|/)',m[2],re.I) else m[1]+posixpath.normpath(posixpath.join(posixpath.dirname(rel),m[2]))+')',expected)
 if sha(f)!=h or body!=expected:part_bad.append(rel)
ck('reading projection source parity and raw spec self-contained',len(parts)==12 and not part_bad and any(x[0]==SP.relative_to(P).as_posix() and x[2]==newreq for x in parts),part_bad)
export=txt(P/'READONLY-EXPORT.md'); ck('machine projection same inputs',all(txt(P/x) in export for x in ('governance/target-snapshot.json','acceptance/checkrun-contract.tsv','governance/change-plan.tsv')),None)
refs=[]
for f in P.rglob('*.md'):
 for ref in re.findall(r'\]\(([^\s)]+)\)',txt(f)):
  if re.match(r'^([a-z]+:|#|/)',ref,re.I):continue
  x=(f.parent/ref.split('#')[0]).resolve()
  if not x.is_relative_to(R) or not x.exists():refs.append((f.relative_to(P).as_posix(),ref))
ck('no dangling literal file links',not refs,refs)
missing=[x for x in tsv(E/'named-term-diff.tsv') if not x['execution_body_line_spans']]; ck('literal keyword report and independent inputs',not missing and len(tsv(E/'historical-spec-parity.tsv'))==66 and len(tsv(E/'methods-source-parity.tsv'))==152,{'keyword_rows':len(tsv(E/'named-term-diff.tsv')),'literal_missing':len(missing),'not_semantic_closure':True})
if '--sealed' in sys.argv:
 m=js(G/'manifest.json'); mismatch=same_tree(P,rows(m['files'])); fset={x['path'] for x in m['files']}; actual={f.relative_to(P).as_posix() for f in P.rglob('*') if f.is_file() and f!=G/'manifest.json'}; aggregate=hashlib.sha256(json.dumps(m['files'],ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
 ck('sealed manifest all file paths and bytes',not mismatch and fset==actual and m['payload_sha256']==aggregate and m['status']=='AMBP_PARTIAL',{'difference':sorted(fset^actual),'bad':mismatch,'files':len(fset),'payload_sha256':aggregate})
print(json.dumps({'checks':checks,'failures':fail,'scope':'document properties only; no production acceptance or detached trust root'},ensure_ascii=True,indent=2));sys.exit(bool(fail))
