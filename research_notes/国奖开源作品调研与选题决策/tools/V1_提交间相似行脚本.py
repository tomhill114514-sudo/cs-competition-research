# V1 复核 NPUcore-IMPACT 用的提交间相似行统计（git 只读）。用法：python3 本脚本 <仓库> <新提交> <基础提交>
import subprocess,sys,re
from difflib import SequenceMatcher
repo,new,base=sys.argv[1:4]
def files(c):
    out=subprocess.run(['git','-C',repo,'ls-tree','-r','--name-only',c,'os/src'],capture_output=True,text=True).stdout.split('\n')
    return [f for f in out if f.endswith('.rs')]
def lines(c,f):
    r=subprocess.run(['git','-C',repo,'show',f'{c}:{f}'],capture_output=True,text=True,errors='ignore')
    if r.returncode: return None
    return [l.strip() for l in r.stdout.split('\n') if l.strip()]
bf=set(files(base)); tot=same=0; skipped=0
for f in files(new):
    L=lines(new,f)
    if L is None: skipped+=1; continue
    # drop padding
    L=[l for l in L if not re.fullmatch(r"(abc)+|static LONG_STRING.*",l)]
    tot+=len(L)
    if f in bf:
        B=lines(base,f) or []
        sm=SequenceMatcher(None,B,L,autojunk=False)
        same+=sum(b.size for b in sm.get_matching_blocks())
print(f'new={new} base={base} nonempty={tot} same={same} ratio={same/max(tot,1):.3f} skipped_blobs={skipped}')
