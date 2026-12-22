# V1 链接可达性检查。在仓库根目录运行；结果写到 /tmp
import csv,re,subprocess,urllib.parse,collections,json,sys
from concurrent.futures import ThreadPoolExecutor
rows=list(csv.DictReader(open('交付成果/02_获奖项目与仓库证据.csv',encoding='utf-8-sig')))
urls=collections.OrderedDict()
for x in rows:
    for col in ('获奖证据链接','仓库链接'):
        for u in re.findall(r'https?://[^\s;；，,）)」"]+',x[col]):
            u=u.rstrip('。.')
            urls.setdefault(u,{'cols':set(),'P':set()})
            urls[u]['cols'].add(col); urls[u]['P'].add(x['P编号'])
def enc(u):
    u=u.split('#')[0]
    p=urllib.parse.urlsplit(u)
    return urllib.parse.urlunsplit((p.scheme,p.netloc,urllib.parse.quote(urllib.parse.unquote(p.path),safe='/%:@!$&\'()*+,;=-._~'),p.query,''))
def isrepo(u):
    return re.match(r'https://(github\.com|gitlab\.eduxiji\.net|gitee\.com|gitlab\.com)/[^/]+/[^/#?]+/?$',u) is not None
def curl(u):
    r=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','-L','--max-time','15',enc(u)],capture_output=True,text=True)
    return r.stdout.strip(),r.returncode
def lsr(u):
    r=subprocess.run(['timeout','30','git','ls-remote',u.rstrip('/')+('' if u.endswith('.git') else '.git'),'HEAD'],capture_output=True,text=True,env={'GIT_TERMINAL_PROMPT':'0','PATH':'/usr/bin:/bin','HOME':'/root'})
    return r.returncode,(r.stdout.split()[0][:12] if r.stdout.strip() else r.stderr.strip()[:80])
byhost=collections.defaultdict(list)
for u in urls: byhost[urllib.parse.urlsplit(u).netloc.lower()].append(u)
res={}
def work(host):
    blocked=None
    for u in byhost[host]:
        if blocked:
            res[u]=('无法核验·网络策略' if blocked=='policy' else '无法核验·超时/无响应','skip(host '+blocked+')',''); continue
        code,rc=curl(u)
        extra=''
        if isrepo(u) or host=='gitlab.eduxiji.net' and '/-/' not in u:
            lrc,lo=lsr(u); extra=f'ls-remote rc={lrc} {lo}'
            if lrc==0: res[u]=('可达',code,extra); continue
            if 'Username' in lo or 'Authentication' in lo: res[u]=('无法核验·需登录',code,extra); continue
        if code.startswith(('2','3')): cat='可达'
        elif code in ('404','410'): cat='失效'
        elif code=='000':
            if rc==6: cat='失效'; extra+=' DNS失败'
            elif rc==56 or rc==7: cat='无法核验·网络策略'; blocked='policy'
            elif rc==28: cat='无法核验·超时/无响应'; blocked='timeout'
            else: cat=f'无法核验·curl rc={rc}'; blocked='policy'
        elif code in ('401','403','407','429'): cat='无法核验·'+code
        elif code.startswith('5'): cat='无法核验·'+code
        else: cat='其他·'+code
        res[u]=(cat,f'{code}/rc{rc}',extra)
with ThreadPoolExecutor(8) as ex: list(ex.map(work,list(byhost)))
out=csv.writer(open('/tmp/linkchk.csv','w',encoding='utf-8-sig'))
out.writerow(['URL','主机','所在列','P编号','结果','http/curl','ls-remote'])
for u,m in urls.items():
    c=res[u]; out.writerow([u,urllib.parse.urlsplit(u).netloc,'+'.join(sorted(m['cols'])),' '.join(sorted(m['P'])),c[0],c[1],c[2]])
cnt=collections.Counter(res[u][0] for u in urls)
print('unique urls',len(urls),'hosts',len(byhost)); print(cnt)
for u in urls:
    if res[u][0]!='可达': print(res[u][0],'|',' '.join(sorted(urls[u]['P'])),'|',u[:120],'|',res[u][1],res[u][2][:60])
