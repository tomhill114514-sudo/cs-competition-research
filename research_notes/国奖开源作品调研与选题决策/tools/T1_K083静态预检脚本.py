# K083 静态预检：扫描飞桨教程的 Python 代码块，检查语法与 paddle.* 引用是否存在。只解析，不执行教程代码。
# 用法：pip install paddlepaddle==3.3.1；git clone https://github.com/PaddlePaddle/docs；python T1_K083静态预检脚本.py docs/docs/guides
import re,ast,sys,json,os,collections,warnings
warnings.filterwarnings('ignore')
import paddle, importlib
R=sys.argv[1]   # 飞桨 docs 克隆目录下的 docs/guides
def blocks(p):
    s=open(p,encoding='utf-8',errors='replace').read(); L=s.split('\n'); out=[]
    if p.endswith('.md'):
        i=0
        while i<len(L):
            m=re.match(r'^(\s*)(```+|~~~+)\s*([\w+-]*)',L[i])
            if m:
                lang=m.group(3).lower(); j=i+1
                while j<len(L) and not re.match(r'^\s*'+re.escape(m.group(2)),L[j]): j+=1
                out.append((lang,i+2,'\n'.join(L[i+1:j]))); i=j+1
            else: i+=1
    elif p.endswith('.rst'):
        i=0
        while i<len(L):
            m=re.match(r'^(\s*)\.\. (?:code-block|code|sourcecode)::\s*([\w+-]*)',L[i])
            if m:
                ind=len(m.group(1)); j=i+1; b=[]
                while j<len(L) and (not L[j].strip() or len(L[j])-len(L[j].lstrip())>ind):
                    b.append(L[j]); j+=1
                b2=[x for x in b if not re.match(r'^\s*:[\w-]+:',x)]
                out.append((m.group(2).lower(),i+2,'\n'.join(b2))); i=j
            else: i+=1
    elif p.endswith('.ipynb'):
        d=json.loads(s)
        for n,c in enumerate(d['cells']):
            if c['cell_type']=='code': out.append(('python',n,''.join(c['source'])))
    return out
import textwrap
def norm(c):
    c=textwrap.dedent(c); ls=c.split('\n')
    if any(l.startswith('>>>') for l in ls):
        ls=[l[4:] for l in ls if l.startswith(('>>> ','... '))]
    return '\n'.join(('pass #'+l if re.match(r'^\s*[!%]',l) else l) for l in ls)
def resolve(name):
    parts=name.split('.'); o=paddle
    for k,a in enumerate(parts[1:],1):
        try: o=getattr(o,a)
        except AttributeError:
            try: o=importlib.import_module('.'.join(parts[:k+1]))
            except Exception as e: return '.'.join(parts[:k+1]),type(e).__name__
        if not (isinstance(o,type(os)) or isinstance(o,type)): return None
    return None
files=[os.path.join(d,f) for d,_,fs in os.walk(R) for f in fs if f.endswith(('.md','.rst','.ipynb'))]
api=[f for f in files if '/model_convert/convert_from_pytorch/api_difference' in f or 'api_difference' in f]
files=[f for f in files if f not in api]
st=collections.Counter(); bad=[]; syn=[]
for f in sorted(files):
    st['files',f.rsplit('.',1)[1]]+=1
    for lang,ln,code in blocks(f):
        if lang not in('python','python3','py','ipython'): st['other_lang']+=1; continue
        st['py_blocks']+=1
        c=norm(code)
        try: t=ast.parse(c)
        except SyntaxError as e: syn.append((f[len(R)+1:],ln,str(e)[:80])); st['syntax_fail']+=1; continue
        al={}
        for n in ast.walk(t):
            if isinstance(n,ast.Import):
                for a in n.names:
                    if a.name.split('.')[0]=='paddle':
                        al[a.asname or 'paddle']=a.name if a.asname else 'paddle'
                        r=resolve(a.name)
                        if r: bad.append((f[len(R)+1:],ln,a.name,r))
            elif isinstance(n,ast.ImportFrom) and n.module and n.module.split('.')[0]=='paddle':
                for a in n.names:
                    if a.name=='*': continue
                    full=n.module+'.'+a.name; al[a.asname or a.name]=full
                    r=resolve(full)
                    if r: bad.append((f[len(R)+1:],ln,full,r))
        al.setdefault('paddle','paddle'); uses=False
        for n in ast.walk(t):
            if isinstance(n,ast.Attribute):
                x=n;ps=[]
                while isinstance(x,ast.Attribute): ps.append(x.attr); x=x.value
                if isinstance(x,ast.Name) and x.id in al:
                    uses=True; full=al[x.id]+'.'+'.'.join(reversed(ps)); r=resolve(full)
                    if r: bad.append((f[len(R)+1:],ln,full,r))
        if uses: st['paddle_blocks']+=1
print(paddle.__version__, dict(st), 'api_difference excluded', len(api))
u={}
for f,ln,full,r in bad: u.setdefault((f,ln,r[0]),r[1])
print('missing refs',len(u),'files',len({k[0] for k in u}),'blocks',len({k[:2] for k in u}))
c=collections.Counter(k[2] for k in u); print(c.most_common(60))
print('syntax fails'); [print(x) for x in syn]
