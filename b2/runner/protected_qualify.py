#!/usr/bin/env python3
"""Trusted GitHub-hosted wrapper. Runs the default-branch runner on candidate data only."""
import argparse,hashlib,json,os,subprocess,sys
from pathlib import Path

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--candidate',required=True); ap.add_argument('--receipt',default='protected-receipt.json'); a=ap.parse_args()
 c=Path(a.candidate)
 run_id=os.environ.get('GITHUB_RUN_ID',''); run_attempt=os.environ.get('GITHUB_RUN_ATTEMPT',''); cand=os.environ.get('CANDIDATE_SHA','')
 if not (os.environ.get('GITHUB_ACTIONS') and run_id and cand): raise SystemExit('protected context missing')
 tmp=Path('trusted-untrusted-receipt.json')
 cmd=[sys.executable,'-B','b2/runner/run_acceptance.py','--self-check','--receipt',str(tmp),
      '--exact',str(c/'b2/exact-set.tsv'),'--oracle',str(c/'b2/oracle/expected.json'),
      '--cases','acceptance/cases.tsv','--fixtures',str(c/'b2/fixtures/fixture-manifest.json'),
      '--manifest',str(c/'b2/manifest.json'),'--freeze',str(c/'b2/b2-freeze.json'),
      '--known','b2/synthetic/known-good.json','--known-bad','b2/synthetic/known-bad.json']
 r=subprocess.run(cmd,capture_output=True,text=True)
 try: receipt=json.loads(tmp.read_text(encoding='utf-8'))
 except Exception: receipt={'structural_errors':['RUNNER_RECEIPT_MISSING'],'known_bad_errors':[],'mutants':{}}
 ok=(r.returncode==0 and not receipt.get('structural_errors') and receipt.get('known_bad_errors') and all(receipt.get('mutants',{}).values()))
 out=dict(receipt)
 out.update({'trust_state':'GITHUB_HOSTED_UNPROTECTED','status':'HOSTED_STRUCTURAL_CHECK' if ok else 'FAIL',
  'repository':os.environ.get('GITHUB_REPOSITORY',''),'run_id':run_id,'run_attempt':run_attempt,
  'candidate_sha':cand,'workflow_ref':os.environ.get('GITHUB_WORKFLOW_REF',''),
  'trusted_runner_sha256':sha('b2/runner/run_acceptance.py'),'trusted_cases_sha256':sha('acceptance/cases.tsv'),
  'product_claim':None,'protected_context':False,'note':'GitHub-hosted structural check only; environment/ruleset protection is not proven; not B3/product PASS.'})
 Path(a.receipt).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
 print(json.dumps(out,ensure_ascii=False,indent=2)); return 0 if ok else 1

if __name__=='__main__': sys.exit(main())
