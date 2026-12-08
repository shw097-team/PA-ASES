from pathlib import Path, PurePosixPath
import copy, csv, hashlib, json, posixpath, re, sys

R=Path(r'C:\Projects\Agent_Workspace\PA-ASES_Workspace'); REV='2026.12.08-local.5-step0a'; A=R/'PA-ASES_AMBP'; L=A/'revisions/2026.12.05-local.2'; P=Path(__file__).resolve().parents[1]; E=P/'evidence'; G=P/'governance'; AT=P/'acceptance'; CH=P/'openspec/changes/build-private-ase-stack'; S=CH/'specs/private-engineering/spec.md'; IB=A/'PA-ASES_AMBP_整合藍圖.md';
def read(f):return f.read_text(encoding='utf-8-sig')
def js(f):return json.loads(read(f))
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def tsv(f):
 with f.open(encoding='utf-8-sig',newline='') as h: return list(csv.DictReader(h,delimiter='\t'))
def render(f,text): f.write_text(text.rstrip()+'\n',encoding='utf-8',newline='\n')
def jdump(f,value):render(f,json.dumps(value,ensure_ascii=False,indent=2))
def inventory(p):return {f.relative_to(p).as_posix():{'path':f.relative_to(p).as_posix(),'bytes':f.stat().st_size,'sha256':sha(f)} for f in sorted(p.rglob('*')) if f.is_file()}

def check(code,condition,detail=None):
 results[code]={'ok':bool(condition),'detail':detail}
 if not condition: failures.append(code)

PROJ=['MASTER-BLUEPRINT.md','BOOTSTRAP-START.md',*(x.relative_to(P).as_posix() for x in sorted((P/'blueprint').glob('*.md'))),*( (CH/x).relative_to(P).as_posix() for x in ['proposal.md','design.md','tasks.md','specs/private-engineering/spec.md'] )]
READER=P/'PA-ASES_AMBP_MASTER_單一版.md'; EXPORT=P/'READONLY-EXPORT.md'
def relinks(text,origin):
 def sub(m):
  target=m[2]
  if target.startswith(('#','/')) or re.match(r'^[\w-]+:',target):return m[0]
  return m[1]+posixpath.normpath(posixpath.join(posixpath.dirname(origin),target))+')'
 return re.sub(r'(\]\()([^\s)]+)\)',sub,text)
def projection_body(rel):
 src=P/rel; text=read(src)
 return text if src==S else relinks(text,rel)
def portable_transport():
 target=js(G/'target-snapshot.json'); q=target['ordered_active_deltas'][0]; ap=js(G/'approval.json') if (G/'approval.json').exists() else None
 check='acceptance/check-transport-projection.py'; cr='acceptance/checkrun-contract.tsv'; cp='governance/change-plan.tsv'
 workflow={'kind':'AMBP_CANDIDATE_LOCAL_WORKFLOW_TEMPLATE','trigger':'manual private validation after actual authorization; inert by default', 'permissions':{'network':False,'filesystem':'read-only','release':False},'steps':[{'id':'check-projection','argv':['python','-B',check,READER.name],'failure':'HOLD malformed projection; preserve raw'},{'id':'native-readback','argv':['openspec','validate',CH.name,'--type','change','--strict','--no-interactive','--json'],'failure':'HOLD invalid spec; no state changes'},{'id':'review-blockers','consume':['BOOTSTRAP-START.md','AMBP-RESULT.md'],'failure':'HOLD impaired scope, no publisher or controller'}]}
 config={'kind':'materialization template, not runtime grant','revision':REV,'target_sha256':q['sha256'],'native_spec':q['ref'],'spec_writer':'OpenSpec 2.0.0','execution_controller':'Codex Native; one only','scope':'private candidate diagnostics only','artifact_manifest':'governance/manifest.json','approval':ap,'exact_set_freeze':None,'release_allowed':False,'on_missing_permission_or_trust':'HOLD; no B2/B3 or publishing','template_products_executed':0}
 tables={'change_plan':read(P/cp),'required_checks':read(P/cr)}
 summary={'revision':REV,'target_sha256':q['sha256'],'target':target['state'],'claim':'AMBP_APPROVED / APPROVED_TARGET' if ap else 'AMBP_PARTIAL / PROPOSED','required_gates':['G01–G10 per predeclared scope','PB4/B1 before B2','B2 frozen before B3'],'applicability':{'document_candidate':'AMBP repair candidate only','pb':'PRE_BOOTSTRAP_HOLD','product':'PRODUCT_HOLD','b2':'not admitted','b3_b7':'not executed'},'current_gates':{'document_verification':'evidence/document-verification.json','native_readback':'evidence/codex-local-native-readback.json','pb4':'MISSING','product':'MISSING'},'case_registry_rows':len(tsv(AT/'cases.tsv')),'pb_variant_rows':len(tsv(AT/'pb-negative-variants.tsv')),'native_task_status_authority':(CH/'tasks.md').relative_to(P).as_posix(),'approval':ap,'pb':'PRE_BOOTSTRAP_HOLD','product':'PRODUCT_HOLD','release_allowed':False,'change_plan_paths':[x['path'] for x in tsv(P/cp)],'required_check_ids':[x['required_check_name'] for x in tsv(P/cr)],'table_sha256':{k:hashlib.sha256(t.encode()).hexdigest() for k,t in tables.items()}}
 entries=[('workflow','json',json.dumps(workflow,ensure_ascii=False,indent=2)),('script','python',read(P/check)),('config','json',json.dumps(config,ensure_ascii=False,indent=2)),('machine_summary','json',json.dumps(summary,ensure_ascii=False,indent=2)),('change_plan','tsv',tables['change_plan']),('required_checks','tsv',tables['required_checks'])]
 return '\n'.join(f'### {key}\n\n<!-- AMBP-TRANSPORT {key} -->\n```{lang}\n{txt.rstrip()}\n```\n<!-- /AMBP-TRANSPORT -->\n' for key,lang,txt in entries)

def make_projections():
 assert P==A/'revisions'/REV and P.resolve()==P
 body=f'# PA-ASES AMBP｜單一唯讀全文 · {REV}\n\n由 `evidence/verify-repair.py --render` 建立。正文、design/tasks 與 spec 可完整閱讀；修改只走 [MASTER](MASTER-BLUEPRINT.md) 的唯一原生路徑，不用本投影寫回。\n'
 body+='\n## 1. 輸入清冊與定位\n\n本地原件不嵌入；定位、檔案指紋、來源角色分開。以下清冊與 [source lock](evidence/source-lock.tsv) 同版。\n\n```tsv\n'+read(E/'source-lock.tsv')+'```\n'
 body+='\n## 2. 權威順序與目前差量\n\n'+projection_body('governance/authority.md')
 body+='\n## 3. 架構責任與禁止範圍\n\n一個 Portable Core、兩入口、唯一 OpenSpec，工程／資格／產品三 Runtime。候選不是批准或真合格，最新責任由內嵌 PACK03 與 native plan 落地。\n'
 body+='\n## 4. 研究支援與時效限制\n\n原始報告的選型背景不當批准，技術主張以實際宿主與適用證明，無要求的歷史評論數據未核不推最優；方法與原始路由在內嵌正文。\n'
 body+='\n## 5. 完整四 PACK 與唯一規格原樣閱讀\n'
 for rel in PROJ: body+=f'\n<!-- BEGIN read-only projection: {rel}; raw sha256={sha(P/rel)} -->\n\n'+projection_body(rel)+'\n<!-- END read-only projection -->\n'
 body+='\n## 6. 實作與驗收接續\n\n先 PB/B1，再以 B2 真信任根校準，B3 真薄切，B4 全範圍，B5/B6 自舉，B7 同件交付。真適用門檻不得借本輪文件結果；[逐案設計](acceptance/phase-case-bindings.tsv)、[施工索引](governance/slice-interfaces.tsv)。\n'
 body+='\n## 7. 未閉風險及恢復\n\n'+projection_body('AMBP-RESULT.md')
 body+='\n## 8. 可抽取 Workflow／Script／Config／三表\n\n以下為唯讀傳輸；workflow 是本地候選驗證 recipe，不自動執行／merge／公開，不是 product runner 或保護發布。\n\n'+portable_transport()
 render(READER,body)
 export=f'# PA-ASES AMBP｜唯讀傳輸摘錄 · {REV}\n\n下列從[同版單一全文](PA-ASES_AMBP_MASTER_單一版.md)使用同一程序生成；不可寫回。核對 [manifest](governance/manifest.json) 與 [入口](BOOTSTRAP-START.md)。\n'
 export+='\n## Snapshot（唯讀）\n\n```json\n'+read(G/'target-snapshot.json')+'```\n\n'+portable_transport()
 render(EXPORT,export)

def srctable(path,lo,hi):
 for line_no,s in enumerate(read(path).splitlines(),1):
  if lo<=line_no<=hi and s.startswith('|'):
   yield line_no,[x.strip() for x in s.strip('|').split('|')]

def source_cases(d):
 expected={}
 def add(group,key,n):
  cid=group+':'+key
  assert cid not in expected,cid
  expected[cid]=group+':L'+str(n)
 for n,x in srctable(d['SRC04'],739,852):
  k=x[0]
  if re.fullmatch('T[0-9]{2}|P0-[0-9]{2}|[QS][0-9]{2}',k): add('SRC04',('semantic:' if k.startswith('S') else '')+k,n)
 for n,x in srctable(d['SRC05'],1,1079):
  k=x[0].split()[0] if x[0].split() else ''
  if re.fullmatch(r'REQ-\d{3}',k) and len(x)>2 and (m:=re.match(r'AC-\d{3}',x[2])): add('SRC05',m[0],n)
  elif 730<=n<=891 and re.fullmatch(r'AC-[QS]\d{2}|G[0-8QS]|T\d{2}',k): add('SRC05',k,n)
 for n,x in srctable(d['SRC06'],790,859):
  k=x[0]
  if (n<817 and re.fullmatch(r'G-[A-Z]+',k)) or (n>=817 and re.fullmatch(r'T-[A-Z0-9-]+',k)): add('SRC06',k,n)
 for n,x in srctable(d['CTRL01'],250,615):
  k=x[0].split()[0] if x[0].split() else ''
  if re.fullmatch(r'(?:PB-G|G|BX|AC)\d{2}',k):add('CTRL01',k,n)
 for n,s in enumerate(read(d['CTRL01']).splitlines(),1):
  if s.startswith('PB 必需負測最低族'):
   for i in range(1,11):add('CTRL01',f'PB-N{i:02}',n)
 for n,x in srctable(d['CTRL03'],814,823):
  if re.fullmatch(r'PB-N\d{2}',x[0]):add('CTRL03',x[0],n)
 return expected

def topology(edges):
 visited=set(); left=set(edges)
 while ready:={x for x in left if set(edges[x])<=visited}: left-=ready; visited|=ready
 return not left

def reqs(text):
 d={}
 for a,b in re.findall(r'^### Requirement: (REQ-\d{3} [^\n]+)\n([\s\S]*?)(?=^### Requirement:|\Z)',text,re.M):
  sc={i:j.strip() for i,j in re.findall(r'^#### Scenario: ([^\n]+)\n([\s\S]*?)(?=^#### Scenario:|\Z)',b,re.M)}
  d[a]={'shall':b.split('#### Scenario:')[0].strip(),'scenarios':sc}
 return d

def guard(p,trial,orig,expected,checks):
 bad=set(); files,current,archive,state,units,cases,variants,edges,txt,delivery=trial
 if len(files)!=1 or current or archive: bad.add('WRITER_STATE')
 if len(re.findall(r'^- \[ \]',state,re.M))!=12 or re.search(r'^- \[[xX]\]',state,re.M): bad.add('TASK_STATE')
 if set(units)!=checks or any(len(x.strip())<100 for x in units.values()): bad.add('UNIT_BODY')
 ids=[r['case_id'] for r in cases]; union=set(ids)|{x['alias'] for x in variants}
 if set(ids)!=(set(expected)-{x for x in expected if x.startswith('CTRL03:')})|{'AMBP:COMP-REVISE'} or len(set(ids))!=len(ids) or not (set(expected)<=union):bad.add('CASE_SET')
 if any(not r['expected'].strip() or r['status']!='NOT_EXECUTED' for r in cases+variants if 'expected' in r) or any(x['status']!='NOT_EXECUTED' for x in variants):bad.add('FAKE_STATUS')
 for r in cases:
  if r['case_id'].startswith('SRC04:') and (base:=orig.get(r['case_id'])) and r['expected']!=base['expected']:bad.add('EXPECTED_DRIFT')
 if not topology(edges):bad.add('DAG')
 if not all(phrase in txt for phrase in ('EFFECT_UNKNOWN','APPLIED 只讀回、NOT_APPLIED 才','無證據不重新寫','不得寫 `OBSERVED`','不可自簽','同 scope')):bad.add('NEGATIVE_SEMANTIC')
 if not delivery:bad.add('READER_INTEGRITY')
 return bad

if '--render' in sys.argv:
 make_projections(); print('Generated projections',len(PROJ));sys.exit(0)
results={}; failures=[]
pre=js(E/'baseline-local.2.json'); frozen=inventory(L)
check('local.2 read-only', {x['path']:x for x in pre}==frozen,len(frozen))
lock=tsv(E/'source-lock.tsv'); d={x['id']:R/x['path_relative_to_work_root'] for x in lock}; wrong=[x['id'] for x in lock if not d[x['id']].is_file() or sha(d[x['id']])!=x['sha256'] or len(read(d[x['id']]).splitlines())!=int(x['lines'])];check('22 original/control/audit bytes and lines',len(lock)==22 and not wrong,wrong)
raw=js(E/'codex-local-native-readback.json'); snapshot=js(G/'target-snapshot.json'); spec=read(S); now=reqs(spec); before=reqs(read(L/S.relative_to(P))); show=json.loads(raw['show']['output']); native={x['requirement']['name']:{'shall':x['requirement']['text'],'scenarios':{s['name']:s['rawText'] for s in x['requirement']['scenarios']}} for x in show['deltas']}; changes=json.loads(raw['changes']['output'])['changes']; tasks=read(CH/'tasks.md');
check('native exact bytes and CLI values',all(raw[k]['exit']==0 for k in ('version','validate','show','status','current','changes','git_hash','git_v','python','node')) and raw['version']['output'].strip()=='2.0.0' and sha(S)==raw['subject_sha256']==snapshot['ordered_active_deltas'][0]['sha256'] and len(now)==show['deltaCount']==27 and native==now and json.loads(raw['validate']['output'])['summary']['totals']=={'items':1,'passed':1,'failed':0}, {'req':len(now),'scenario':sum(len(x['scenarios']) for x in now.values()),'spec_sha256':sha(S)})
check('native old scenarios retained verbatim',all(k in now and b['shall']==now[k]['shall'] and b['scenarios'].items()<=now[k]['scenarios'].items() for k,b in before.items()))
ap_state=snapshot.get('state'); ap=snapshot.get('approval'); grant=js(G/'grant.json'); ap_file=js(G/'approval.json') if (G/'approval.json').exists() else None
approved=(ap_state=='PROPOSED' and ap is None and grant.get('approved_target') is None) or (ap_state=='APPROVED_TARGET' and isinstance(ap,dict) and ap.get('approval_id') and ap.get('subject_sha256')==sha(S) and ap.get('product_claim') is None and ap_file and ap_file.get('subject_sha256')==sha(S) and grant.get('approved_target',{}).get('sha256')==sha(S) and grant.get('activation_event',{}).get('sha256')==sha(S) and grant.get('product_claim') is None)
check('one target and no qualification claim',len(snapshot['ordered_active_deltas'])==1 and approved and snapshot['exact_set_freeze'] is None and not json.loads(raw['current']['output'])['specs'] and len(changes)==1 and changes[0]['name']==CH.name and changes[0]['completedTasks']==0 and changes[0]['totalTasks']==12)
expected=source_cases(d); cases=tsv(AT/'cases.tsv'); base={r['case_id']:r for r in tsv(L/'acceptance/cases.tsv')}; current={r['case_id']:r for r in cases}; alias=tsv(AT/'pb-negative-alias.tsv'); var=tsv(AT/'pb-negative-variants.tsv'); observed={r['case_id']:r['source'] for r in cases if r['case_id']!='AMBP:COMP-REVISE'}; observed.update({r['alias']:r['source'] for r in alias}); dq=[(k,v,observed.get(k)) for k,v in expected.items() if v!=observed.get(k)]
check('source-derived case parity incl T-E2E',len(expected)==300 and len(cases)==291 and not dq and set(observed)==set(expected) and set(current)-set(base)=={'SRC06:T-E2E'} and len(alias)==10 and current['SRC06:T-E2E']['original']==read(d['SRC06']).splitlines()[828], {'source_count':len(expected),'observed':len(observed),'mismatch':dq,'unexpected':sorted(set(observed)-set(expected))})
check('native case links and historical expected',all(x in current and (current[x]['expected']==v['expected'] or x.startswith('CTRL01:PB-N')) for x,v in base.items()) and all(x['case_id'] in current and x['req'] in {y.split()[0] for y in now} for x in tsv(AT/'links.tsv')) and all(x['status']=='NOT_EXECUTED' for x in cases))
vid=[x['variant_id'] for x in var]; check('26 predeclared PB child conditions, not runs',len(vid)==len(set(vid))==26 and {x['parent'] for x in var}=={x['parent'] for x in alias} and 'CTRL01:PB-N07:EMPTY_RESULT' in vid and all(x['expected_first_fail'] and x['expected_no_effect_or_result'] and x['status']=='NOT_EXECUTED' for x in var))
slices=tsv(G/'slice-interfaces.tsv'); edges={x['slice']:x['dependencies'].split(',') if x['dependencies'] else [] for x in slices}; b=tsv(AT/'phase-case-bindings.tsv'); names={n.split()[0] for p in now.values() for n in p['scenarios']}; p0={x['case_id'] for x in b if x['case_id'].startswith('SRC04:P0-')}; check('phase slice graph and case refs',len(edges)==12 and topology(edges) and set(re.findall(r'^- \[ \].*?(slice:S\d\d)',tasks,re.M))==set(edges) and all(x in current for y in slices for x in y['observable_case_refs'].split(',')) and p0=={f'SRC04:P0-{i:02}' for i in range(1,51)} and all(set(x['scenario_ref'].split(','))<=names for x in b if x['case_id'] in p0),{'edge_count':sum(map(len,edges.values())),'poc0_bound':len(p0),'phase_bindings':len(b)})
check('fixture branch regression', all(phrase in next(x['procedure'] for x in b if x['case_id']==k) for k,phrase in [('SRC04:P0-16','DUPLICATE_DELETED'),('SRC04:P0-26','EFFECT_UNKNOWN')]))
public=js(AT/'poc0-public-fixture.json')['fixtures'];check('public fixture byte identity and boundary',bytes.fromhex(public['A']['bytes_hex'])==bytes.fromhex(public['C']['bytes_hex'])!=bytes.fromhex(public['B']['bytes_hex']) and public['LIMIT_PLUS_ONE']['repeat_count']==public['LIMIT_EXACT']['repeat_count']+1 and public['A']['file_name']==public['B']['file_name'])
pp='\n'.join(read(f) for f in sorted((P/'blueprint').glob('0[1-4]-*.md'))); units={a:b for a,b in re.findall(r'^## (0[1-4]\.\d+) [^\n]+\n([\s\S]*?)(?=^## |\Z)',pp,re.M)}; chk=set(re.findall(r'^\| (0[1-4]\.\d+) ',read(IB),re.M));
parts=re.findall(r'<!-- BEGIN read-only projection: ([^;]+); raw sha256=([0-9a-f]{64}) -->\n\n([\s\S]+?)\n<!-- END read-only projection -->',read(READER)); deliv=[a for a,_,_ in parts]==PROJ and all(sha(P/a)==h and t==projection_body(a) for a,h,t in parts); check('canonical single reader and transfer projection',deliv and all(read(P/x) in read(EXPORT) for x in ('governance/target-snapshot.json','acceptance/checkrun-contract.tsv','governance/change-plan.tsv')))
import runpy
transfer=runpy.run_path(str(AT/'check-transport-projection.py'),run_name='ambp_transport_decoder')
reader_bytes=read(READER); ex=read(EXPORT); pc_error=None; tp={}
try:
 tp=transfer['validate'](reader_bytes)
 assert portable_transport().strip() in reader_bytes and portable_transport().strip() in ex
 assert transfer['blocks'](reader_bytes)['script']==read(AT/'check-transport-projection.py').rstrip()
except (ValueError,KeyError,AssertionError,SyntaxError,TypeError) as exc: pc_error=str(exc)
vm={}
cp=transfer['blocks'](reader_bytes)['change_plan'] if not pc_error else ''
for key,variant in [('wrong-shape',reader_bytes.replace('<!-- AMBP-TRANSPORT workflow -->','<!-- missing workflow -->',1)),('missing standard heading',reader_bytes.replace('## 8. 可抽取','## 可抽取',1)),('changed declared table payload',reader_bytes.replace(cp,cp+'\nunknown\tA\tB\tC',1) if cp else reader_bytes),('false release',reader_bytes.replace('"release_allowed": false','"release_allowed": true'))]:
 try: transfer['validate'](variant)
 except (ValueError,KeyError,AssertionError,SyntaxError,TypeError): vm[key]=True
 else: vm[key]=False
check('single self-contained UTF-8 transport plus four fail-closed negatives',pc_error is None and tp.get('release_allowed') is False and all(vm.values()),{'transport':tp,'mutants':vm,'error':pc_error})
trial=(list((P/'openspec').rglob('spec.md')),list((P/'openspec/specs').rglob('*.md')),list((P/'openspec/changes/archive').rglob('*.md')),tasks,units,cases,var,edges,spec,deliv)
base_violations=guard(P,trial,base,expected,chk); check('baseline guard and 36 distinct IB units',len(units)==36 and not base_violations,sorted(base_violations))
mutants=[]
def test(label,code,i,thing):
 m=list(trial);m[i]=thing; mutants.append((label,code,sorted(guard(P,m,base,expected,chk))))
for u in sorted(units): test('empty '+u,'UNIT_BODY',4,{**units,u:''})
test('second writer','WRITER_STATE',0,[S,S]);test('premature synchronization','WRITER_STATE',1,[S]);test('premature archive','WRITER_STATE',2,[S]);test('false task completion','TASK_STATE',3,tasks.replace('[ ]','[x]',1))
for key in ['SRC04:T30','SRC04:P0-38','SRC06:T-E2E']:
 test('removed '+key,'CASE_SET',5,[x for x in cases if x['case_id']!=key]);test('duplicate '+key,'CASE_SET',5,[*cases,current[key]])
for st in ['SKIP','PASS','']:
 clone=copy.deepcopy(cases); clone[0]['status']=st;test('fake result '+st,'FAKE_STATUS',5,clone)
clone=copy.deepcopy(cases);next(r for r in clone if r['case_id']=='SRC04:P0-38')['expected']='允許 partial';test('alter P0 expected after fail','EXPECTED_DRIFT',5,clone)
clone=copy.deepcopy(edges);clone['slice:S01']=['slice:S12'];test('B2-like cycle in existing graph','DAG',7,clone)
for phrase in ['無證據不重新寫','不得寫 `OBSERVED`','不可自簽']:
 assert phrase in spec;test('heading retained, losing '+phrase,'NEGATIVE_SEMANTIC',8,spec.replace(phrase,'（缺條件）'))
test('edited derived evidence digest','READER_INTEGRITY',9,False)
miss=[x for x in mutants if x[1] not in x[2]];check('representative static mutation guards',not miss,{'matched':len(mutants)-len(miss),'total':len(mutants),'miss':miss})
reqids={k.split()[0] for k in now}; owner_rows=tsv(G/'owner-lines.tsv'); trace_rows=tsv(G/'intent-trace.tsv'); owner_ids={r['id'] for r in owner_rows}; trace_by_id={}
for r in trace_rows:
 base=r['locator'].split('.')[0]
 if base in trace_by_id: trace_by_id[base]=None
 else: trace_by_id[base]=r
owner_missing=sorted(owner_ids-set(trace_by_id)); owner_text_bad=sorted(base for base in owner_ids if trace_by_id.get(base) and trace_by_id[base]['source_text']!=next(r['exact_line'] for r in owner_rows if r['id']==base))
trace_bad=sorted(r['locator'] for r in trace_rows if (r['disposition']=='CANDIDATE_MAPPING' and (not set(r['req'].split(','))<=reqids or not (r['ac'].strip() or r['task'].strip()))) or (r['task'].strip() and not set(r['task'].split(','))<=set(edges)) or not r['rationale'].strip())
check('all owner lines have one semantic trace and every mapping is structurally complete',len(owner_rows)==279 and len(owner_ids)==279 and not owner_missing and not owner_text_bad and not trace_bad,{'owner_lines':len(owner_ids),'trace_rows':len(trace_rows),'missing':owner_missing[:8],'text_mismatch':owner_text_bad[:8],'bad_trace':trace_bad[:8]})
atoms=tsv(E/'repair-atom-delta.tsv');
check('source delta samples read own original bytes (not a full semantic check)',len({a['source'].split(':')[0] for a in atoms})==9 and all((m:=re.fullmatch(r'(SRC\d{2}):L(\d+)',a['source'])) and read(d[m[1]]).splitlines()[int(m[2])-1]==a['original'] and sha(d[m[1]])==a['file_sha256'] and set(a['native_req'].split(','))<=reqids and set(a['case'].split(','))<=set(current) and set(a['slice'].split(','))<=set(edges) for a in atoms), len(atoms))

# local.4 review guard: structural design coverage; not an independent acceptance oracle.
old_version = A/'revisions/2026.12.05-local.3'
bthin={'SRC06:T-E2E','SRC06:T-NEG','SRC06:T-RAW'} | {f'SRC04:P0-{i:02}' for i in (1,4,24,31,32,48)}
fields={'fixture_precondition','procedure','negative_control','authoritative_observation','applicability','oracle_entry','phase','task','source_expected','scenario_ref','scope_mode','required_condition','evidence_stage'}
def route_bad(rows):
 idx={r['case_id']:r for r in rows}; why=set()
 if len(idx)!=len(rows) or set(idx)!=set(current):why.add('ROUTE_EXACT_SET')
 if any(not all(r.get(k,'').strip() for k in fields) or r['status']!='NOT_EXECUTED' for r in rows):why.add('ROUTE_FIELDS_STATUS')
 if any(r['case_id'] in current and any(r[x]!=current[r['case_id']][c] for x,c in (('source_expected','expected'),('source','source'),('outcome','outcome'),('req','req'))) for r in rows):why.add('SOURCE_EXPECTED_CHANGE')
 if any(not set(r['task'].split(','))<=set(edges) or not set(r['scenario_ref'].split(','))<=names for r in rows):why.add('NATIVE_LOCATOR')
 if any(k in idx and ('B3 thin' not in idx[k]['phase'] or not re.search(r'(?:^|[；/\s])B7(?:[\s/；]|$)',idx[k]['phase'])) for k in bthin):why.add('THIN_PHASE')
 if any(k in idx and not all(q in idx[k]['authoritative_observation'] for q in need) for k,need in {'SRC06:T-E2E':['真 Chat','Builder 真接收','checkpoint'],'SRC04:P0-48':['原 workflow checkpoint','P0-24','剩餘 grant/budget'],'SRC04:semantic:S12':['逐輪 trajectory','權威 fact/action','中文 guide']}.items()):why.add('OBSERVABLE_READBACK')
 for k in ('SRC04:Q10','SRC04:Q11','SRC04:Q12'):
  if k in idx and not all(q in idx[k]['applicability'] for q in ('合成已准 scope 獨立判定','paper','不可借')):why.add('DOMAIN_MODE')
 if 'SRC06:G-LIVE' in idx and not ('不適用／未授權' in idx['SRC06:G-LIVE']['phase'] and '真 live 不執行' in idx['SRC06:G-LIVE']['applicability']):why.add('DOMAIN_MODE')
 if any(r['case_id'].startswith('CTRL01:PB-') and not r['phase'].startswith('PB4') for r in rows):why.add('PB_PRODUCT_SEPARATION')
 for k,t in {'CTRL01:AC09':'slice:S08','SRC05:T06':'slice:S08','SRC05:T01':'slice:S01','SRC05:T05':'slice:S04','SRC05:T18':'slice:S09'}.items():
  if k in idx and t not in idx[k]['task'].split(','):why.add('PRODUCER_ROUTE')
 for k in ('SRC06:T-PILOTS','SRC06:G-PILOTS','SRC06:T-LEGACY'):
  if k in idx and 'Greenfield' not in idx[k]['applicability']:why.add('LEGACY_CLAIM')
 for k in ('SRC05:G8','CTRL01:G06','SRC04:T30','SRC06:G-RELEASE'):
  if k not in idx: continue
  a=idx[k]; obs=a['authoritative_observation']; prereq=a['fixture_precondition']; stage=a['evidence_stage']
  if 'S09_PREQUAL:' not in obs or '不消費正式收件' not in stage or '不要求交付後收據' not in prereq:
   why.add('DELIVERY_SELF_WAIT')
  if k in ('SRC05:G8','CTRL01:G06') and ('S10_POSTDELIVERY:' not in obs or not all(w in stage for w in ('不得互借','缺正式收件不得稱 DELIVERED/CLOSED'))):
   why.add('DELIVERY_RECEIPT_SUBSTITUTION')
 for case_id, clues in {'SRC05:AC-011':('薄鏈已通','最小可用','完整目標','下一合法切片'),'SRC05:G5':('最終答案相同','錯工具','錯參數','漏必要核准'),'SRC06:T-ROUTE':('Complex','Product AI','均不可跳過'),'SRC05:AC-022':('Complex','Product AI','均不可跳過')}.items():
  if case_id in idx and not all(c in idx[case_id]['negative_control'] for c in clues):why.add('SEMANTIC_BRANCH_LOSS')
 return sorted(why)
route_mutants=[('omit one','ROUTE_EXACT_SET',b[:-1]),('duplicate one','ROUTE_EXACT_SET',b+[b[-1]])]
for k,field,value,code in (
 ('SRC05:AC-011','negative_control','只要薄鏈綠就等於可用／完成','SEMANTIC_BRANCH_LOSS'),('SRC05:G5','negative_control','答案正確即可 PASS','SEMANTIC_BRANCH_LOSS'),('SRC06:T-ROUTE','negative_control','Complex 擇一取代任何 AI 安全與品質檢查','SEMANTIC_BRANCH_LOSS'),
 ('SRC04:T30','fixture_precondition','必須先有正式 Owner 收件','DELIVERY_SELF_WAIT'),('SRC05:G8','authoritative_observation','S09_PREQUAL: 同件隔離驗收；S09 成功就是正式收件','DELIVERY_RECEIPT_SUBSTITUTION'),('CTRL01:G06','evidence_stage','等真正式收件才允許 S09 驗收','DELIVERY_SELF_WAIT'),('SRC06:G-RELEASE','authoritative_observation','先輸出正式 release 記錄再核驗','DELIVERY_SELF_WAIT'),
 ('SRC04:T11','task','slice:S99','NATIVE_LOCATOR'),('SRC06:T-SET','source_expected','空集合可通過','SOURCE_EXPECTED_CHANGE'),('CTRL01:PB-G09','phase','B7','PB_PRODUCT_SEPARATION'),('SRC06:G-PILOTS','applicability','同一期正式產品一體通過','LEGACY_CLAIM'),('SRC06:G-LIVE','applicability','允許真實交易','DOMAIN_MODE'),('SRC05:T16','negative_control','','ROUTE_FIELDS_STATUS'),('SRC05:T08','status','PASS','ROUTE_FIELDS_STATUS'),('SRC04:P0-48','phase','B4 全案','THIN_PHASE'),('SRC04:P0-48','authoritative_observation','程序重啟','OBSERVABLE_READBACK'),('SRC04:Q10','applicability','paper only','DOMAIN_MODE'),('CTRL01:AC09','task','slice:S11','PRODUCER_ROUTE'),('SRC04:semantic:S12','authoritative_observation','產報告','OBSERVABLE_READBACK')):
 route_mutants.append((k+':'+field,code,[dict(r,**{field:value}) if r['case_id']==k else r for r in b]))
# Preserve each physical/conditional/separate artifact row in SRC04 §8.2; no files are materialized by this guard.
plan_expected = {cols[0]:(n,cols[1],cols[4]) for n,line in enumerate(read(d['SRC04']).splitlines(),1) if 1332<=n<=1359 and len(cols:=line.split('\t'))==5}
plan_rows = tsv(G/'change-plan.tsv')
def planned_rows_bad(rows):
 indexed={a['path']:a for a in rows if a['source'].startswith('SRC04:L')}
 problems=[]
 if len({a['path'] for a in rows})!=len(rows): problems.append('DUPLICATE_PATH')
 if set(indexed)!=set(plan_expected): problems.append('SOURCE_PLAN_EXACT_SET')
 for key in set(indexed)&set(plan_expected):
  r=indexed[key]; n,mode,g=plan_expected[key]
  if (r['source'],r['change_type'].split(' / ')[0],r['gate'])!=(f'SRC04:L{n}',mode,g) or not set(r['req'].split(','))<=reqids or not r['reason'].strip():problems.append('SOURCE_PLAN_WRONG_PROJECTION:'+key)
  if key.startswith('private-trust-root/') and (not re.search(r'HOLD|NOT_PROVISIONED',r['change_type']) or '獨立' not in r['change_authority']):problems.append('PLAN_STEALS_TRUST_AUTHORITY:'+key)
 return sorted(problems)
plan_mutations={
 'omitted source path': 'SOURCE_PLAN_EXACT_SET' in planned_rows_bad([i for i in plan_rows if i['path']!='private-trust-root/frozen/']),
 'changed trust root status': any(x.startswith('PLAN_STEALS_TRUST_AUTHORITY') for x in planned_rows_bad([dict(i,change_type='SEPARATE_TRUST / VERIFIED') if i['path']=='private-trust-root/frozen/' else i for i in plan_rows])),
 'duplicate logical artifact': 'DUPLICATE_PATH' in planned_rows_bad(plan_rows+[plan_rows[0]]),
}
plan_err=planned_rows_bad(plan_rows)
check('SRC04 §8.2 change plan preserves source artifact rows and trust boundary',len(plan_expected)==28 and not plan_err and all(plan_mutations.values()),{'original_rows':len(plan_expected),'candidate_rows':len(plan_rows),'errors':plan_err,'mutants':plan_mutations})
route_err=route_bad(b); misses=[(title,code) for title,code,trialrows in route_mutants if code not in route_bad(trialrows)]; oldphase=tsv(old_version/'acceptance/phase-case-bindings.tsv')
check('local.4 route exact set / same canonical cases bytes',not route_err and (AT/'cases.tsv').read_bytes()==(old_version/'acceptance/cases.tsv').read_bytes() and len(b)-len(oldphase)==177 and len({r['authoritative_observation'] for r in b if r['case_id'] in p0})==50 and len({r['negative_control'] for r in b if r['case_id'].startswith(('SRC04:Q','SRC04:semantic:'))})==24,{'rows':len(b),'old_rows':len(oldphase),'errors':route_err})
check('local.4 route defensive mutations',not misses,{'matched':len(route_mutants)-len(misses),'total':len(route_mutants),'misses':misses})
qualified_names={q for q in names if re.fullmatch(r'REQ-\d{3}\.[A-Z]+-\d+',q)}
def branch_missing(routes):
 return sorted(qualified_names-{q for row in routes for q in row['scenario_ref'].split(',')})
missing_branches=branch_missing(b)
muted_branches=[dict(r,scenario_ref=','.join(q for q in r['scenario_ref'].split(',') if q!='REQ-025.REPAIR-01')) for r in b]
check('concrete native branch reverse index (structural, not a semantic verdict)',not missing_branches and 'REQ-025.REPAIR-01' in branch_missing(muted_branches),{'named_branches':len(qualified_names),'missing':missing_branches,'stripped_branch_rejected':'REQ-025.REPAIR-01' in branch_missing(muted_branches)})
cont={n.split()[0]:body for item in now.values() for n,body in item['scenarios'].items() if '.CONT-' in n}; expected_cont={'REQ-001.CONT-01':'集中問','REQ-002.CONT-01':'獨立列明示需求','REQ-002.CONT-02':'CR_OPEN','REQ-003.CONT-01':'repo checkout','REQ-004.CONT-01':'VER','REQ-014.CONT-04':'十一類','REQ-005.CONT-01':'第二真人','REQ-006.CONT-01':'不能自標 CLOSED','REQ-007.CONT-01':'BLOCKED_EVIDENCE','REQ-009.CONT-01':'old_run_stopped','REQ-010.CONT-01':'frozen ORSP','REQ-011.CONT-01':'milestone','REQ-011.CONT-02':'最小可用','REQ-012.CONT-01':'完整 review/finding','REQ-012.CONT-02':'DELIVERED','REQ-012.CONT-03':'approval-required/decision','REQ-012.CONT-04':'OVE','REQ-012.CONT-05':'tests/evals','REQ-012.CONT-06':'五軸','REQ-012.CONT-07':'整個相關 gate 標 HOLD','REQ-013.CONT-01':'curl pipe shell','REQ-014.CONT-01':'合法人工裁決','REQ-014.CONT-02':'null/缺值','REQ-014.CONT-03':'flag','REQ-015.CONT-01':'NOT_REPRODUCED','REQ-015.CONT-02':'ExternalEffect','REQ-016.CONT-01':'trial 上限','REQ-017.CONT-02':'RetentionPolicy','REQ-017.CONT-03':'兩套 ontology','REQ-018.CONT-01':'NOT_MEASURED','REQ-018.CONT-02':'N/A','REQ-019.CONT-01':'path/branch skip','REQ-019.CONT-02':'FINAL_ACTIVE','REQ-020.CONT-01':'Workflow/Script/Config','REQ-021.CONT-01':'protected roots','REQ-022.CONT-01':'Product AI','REQ-022.CONT-02':'Research-only','REQ-024.CONT-01':'build handoff HOLD','REQ-024.CONT-02':'不能借給 Chat','REQ-025.CONT-01':'不等待','REQ-025.CONT-02':'CONTRACT_REVIEW','REQ-025.CONT-03':'known limitations','REQ-027.CONT-01':'LKG','REQ-027.CONT-02':'event_id'}
check('local.4 targeted (not all source semantics) scenarios',len(cont)==44 and set(cont)==set(expected_cont) and all(phrase in cont[k] for k,phrase in expected_cont.items()) and all(any(k in r['scenario_ref'].split(',') for r in b) for k in cont),{'count':len(cont),'frozen_spec':sha(S)})
check('local.4 native proof and owner scope',sha(S)==raw['subject_sha256']==snapshot['ordered_active_deltas'][0]['sha256'] and Path(raw['target_path'])==A/'revisions'/REV and snapshot['revision']==REV==grant['revision'] and grant['candidate_spec_sha256']==sha(S) and (grant.get('activation_event') is None or (grant['activation_event'].get('sha256')==sha(S) and grant['activation_event'].get('scope'))) and grant['continuation_event']['does_not_extend_product_scope'] is True and sum(len(i['scenarios']) for i in now.values())==156)

if '--sealed' in sys.argv:
 m=js(G/'manifest.json'); found=inventory(P);found.pop('governance/manifest.json'); rows=m['files']; check('same candidate payload exact bytes',found=={x['path']:x for x in rows} and hashlib.sha256(json.dumps(rows,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==m['payload_sha256'])
print(json.dumps({'scope':'static design integrity and real CLI readback only; not PB, protected trust or product','checks':results,'failures':failures},ensure_ascii=True,indent=2));sys.exit(bool(failures))
