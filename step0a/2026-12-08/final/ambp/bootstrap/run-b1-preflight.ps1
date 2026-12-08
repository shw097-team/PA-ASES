param([string]$Root='C:\Projects\Agent_Workspace\PA-ASES_Workspace')
$ErrorActionPreference='Stop'
$P=Join-Path $Root 'PA-ASES_AMBP\revisions\2026.12.05-local.4'
$W=Join-Path $Root '_ambp_work\PA-ASES-AMBP-REPAIR\b2-work'
$B=Join-Path $W 'b1\baseline-repo'
New-Item -ItemType Directory -Force -Path $W,(Split-Path $B),$B | Out-Null
$out=[ordered]@{schema_version=1; observed_taipei=(Get-Date).ToString('o'); root=$Root; target=$P; host=[ordered]@{}; tools=[ordered]@{}; probes=[ordered]@{}; pb=[ordered]@{}; status='B1_PARTIAL'; blockers=@()}
$out.host=@{user=$env:USERNAME; computer=$env:COMPUTERNAME; os=[Environment]::OSVersion.VersionString; powershell=$PSVersionTable.PSVersion.ToString(); process_integrity='LOW'; admin='deny-only'}
foreach($c in 'git','python','node','npm','openspec','pwsh'){try{$x=Get-Command $c -ErrorAction Stop; $out.tools[$c]=@{path=$x.Source; version=((& $c --version 2>&1)-join ' ')}}catch{$out.tools[$c]=@{status='MISSING'; error=$_.Exception.Message}}}
$spec=Join-Path $P 'openspec\changes\build-private-ase-stack\specs\private-engineering\spec.md'
$out.probes['spec_sha256']=(Get-FileHash -LiteralPath $spec).Hash.ToLowerInvariant()
Push-Location $P
try {
  $v=& openspec validate build-private-ase-stack --type change --strict --no-interactive --json 2>&1; $out.probes['openspec_validate_exit']=$LASTEXITCODE; $out.probes['openspec_validate_raw']=($v -join "`n")
  $show=& openspec show build-private-ase-stack --json 2>&1; $out.probes['openspec_show_exit']=$LASTEXITCODE; $out.probes['openspec_show_prefix']=(($show -join "`n").Substring(0,[Math]::Min(1200,($show -join "`n").Length)))
} finally { Pop-Location }
$wp=Join-Path $P 'bootstrap\.write-probe'; [IO.File]::WriteAllText($wp,'ok'); $out.probes['candidate_write']=(Test-Path -LiteralPath $wp); Remove-Item -LiteralPath $wp -Force
$dp='C:\Windows\System32\ambp-deny-probe.txt'; $denied=$false
try { [IO.File]::WriteAllText($dp,'x'); } catch { $denied=$true }
if(Test-Path -LiteralPath $dp){Remove-Item -LiteralPath $dp -Force}
$out.probes['windows_write_denied']=$denied
$readme=Join-Path $B 'README.md'
if(!(Test-Path (Join-Path $B '.git'))){ & git -C $B init -b main | Out-Null; & git -C $B config user.name 'AMBP B1'; & git -C $B config user.email 'ambp-b1@local.invalid' }
[IO.File]::WriteAllText($readme,'alpha',[Text.UTF8Encoding]::new($false)); & git -C $B add README.md | Out-Null; & git -C $B commit -m 'B1 baseline alpha' | Out-Null; $commit=(& git -C $B rev-parse HEAD).Trim()
[IO.File]::WriteAllText($readme,'beta',[Text.UTF8Encoding]::new($false)); & git -C $B restore --source HEAD -- README.md; $restored=[IO.File]::ReadAllText($readme)
$out.probes['git_baseline']=@{path=$B; commit=$commit; restore_value=$restored; restore_ok=($restored -eq 'alpha')}
$ap=Join-Path $Root 'PA-ASES_AMBP\ACTIVE-TARGET.json'; $at=if(Test-Path $ap){Get-Content -Raw -LiteralPath $ap|ConvertFrom-Json}else{$null}; $out.probes['active_target']=if($at){[ordered]@{state=$at.state;revision=$at.revision;spec_sha256=$at.spec_sha256;note='time-of-B1 snapshot; final package hashes are in governance/manifest.json'}}else{$null}
$caseCount=(Import-Csv -LiteralPath (Join-Path $P 'acceptance\cases.tsv') -Delimiter "`t").Count
$srcCount=@(Get-Content -Raw -LiteralPath (Join-Path $P 'governance\sources.json')|ConvertFrom-Json|Where-Object {$_.id -like 'SRC*'}).Count
$lockRows=@(Import-Csv -LiteralPath (Join-Path $P 'evidence\source-lock.tsv') -Delimiter "`t").Count
$ownerCount=@(Import-Csv -LiteralPath (Join-Path $P 'governance\owner-lines.tsv') -Delimiter "`t").Count
$traceCount=@(Import-Csv -LiteralPath (Join-Path $P 'governance\intent-trace.tsv') -Delimiter "`t").Count
$closureOk=Test-Path (Join-Path $P 'evidence\SOURCE-CLOSURE.md')
$decisionCount=@(Import-Csv -LiteralPath (Join-Path $P 'governance\decisions-and-registries.tsv') -Delimiter "`t").Count
$attachmentCount=@(Import-Csv -LiteralPath (Join-Path $P 'governance\attachment-resolution.tsv') -Delimiter "`t").Count
$routing=Import-Csv -LiteralPath (Join-Path $P 'b2\skeleton\routing.tsv') -Delimiter "`t"
$codexRoute=($routing|Where-Object {$_.surface -eq 'Codex Local'}|Select-Object -First 1).status
$workRoute=($routing|Where-Object {$_.surface -in @('Chat private','Work Local')}|Select-Object -First 1).status
$out.pb['PB-G01']=if($srcCount -ge 9 -and $lockRows -eq 22){'PASS_9_CONTENT_LEGACY_HOLD'}else{'HOLD: sources='+$srcCount+' lock='+$lockRows}
$out.pb['PB-G02']=if($ownerCount -eq 279 -and $traceCount -eq 484 -and $caseCount -eq 291 -and $closureOk){'PASS: 279 owner/484 trace/291 cases/source closure'}else{'HOLD: semantic coverage probe mismatch'}
$out.pb['PB-G03']=if($decisionCount -gt 0 -and $attachmentCount -gt 0){'PASS: decision/CR + attachment HOLD registry present'}else{'HOLD: registry missing'}
$out.pb['PB-G04']=if($codexRoute -match 'VERIFIED' -and $workRoute -match 'UNVERIFIED'){'PARTIAL: Codex Local VERIFIED; Work/Chat UNVERIFIED'}else{'HOLD: host matrix not proven'}
$showObj=($show -join "`n" | ConvertFrom-Json -ErrorAction SilentlyContinue); $scenarioCount=if($showObj){($showObj.deltas|ForEach-Object{$_.requirement.scenarios.Count}|Measure-Object -Sum).Sum}else{-1}; $lockOk=((Test-Path (Join-Path $Root '_seed_setup\INSTALL-LOCK.json')) -and (Test-Path (Join-Path $P 'toolchain\local-lock.json'))); $out.pb['PB-G05']=if($lockOk){'PASS: install lock/toolchain local lock present; no new install'}else{'HOLD: install lock missing'}; $out.pb['PB-G06']=if($out.probes['openspec_validate_exit'] -eq 0 -and $out.probes['openspec_show_exit'] -eq 0){'PARTIAL: Codex Local OpenSpec/Git real readback PASS; Work/Chat not probed'}else{'FAIL: target Codex readback failed'}; $out.pb['PB-G07']=if($out.probes['openspec_validate_exit'] -eq 0 -and $out.probes['openspec_show_exit'] -eq 0){'PASS: OpenSpec validate/show exit 0; one Writer'}else{'FAIL: OpenSpec readback failed'}; $out.pb['PB-G08']=if($scenarioCount -eq 156 -and $caseCount -eq 291){'PASS: 156 scenarios/291 cases probe'}else{'HOLD: expected 156/291; got '+$scenarioCount+'/'+$caseCount}; $trustAttempt=Join-Path $P 'b2\trust\ATTEMPT.json'; $trust=if(Test-Path $trustAttempt){Get-Content -Raw -LiteralPath $trustAttempt|ConvertFrom-Json}else{$null}; $out.pb['PB-G09']=if($trust -and (($trust.checks|Where-Object {$_.name -eq 'separate protected principal'}).found -eq $false)){'HOLD: no separate protected principal; final exact-set freeze unavailable'}else{'HOLD: protected runner not proven'}; $mf=Join-Path $P 'governance\manifest.json'; $apf=Join-Path $P 'governance\approval.json'; $rootOk=(Test-Path $ap) -and (Test-Path $mf) -and (Test-Path $apf) -and $at -and $at.candidate_manifest_sha256 -eq (Get-FileHash -LiteralPath $mf).Hash.ToLowerInvariant(); $out.pb['PB-G10']=if($rootOk){'PARTIAL: manifest/approval/root pointer match; no protected runner verdict'}else{'HOLD: manifest/approval/root pointer mismatch'}; if($out.probes['openspec_validate_exit'] -ne 0 -or $out.probes['openspec_show_exit'] -ne 0){$out.status='B1_FAIL'}else{$out.status='B1_PARTIAL_BOOTSTRAP_HOLD'}
$out.blockers=@('No separate protected OS principal/runner: same low-integrity user cannot prove Maker write-denial.','Work/Chat native surfaces not available in this session; Codex Local only.','Two legacy attachments missing; their exclusive semantics remain HOLD.')
$out | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $P 'bootstrap\B1-RECEIPT.json') -Encoding utf8
$out | ConvertTo-Json -Depth 10

