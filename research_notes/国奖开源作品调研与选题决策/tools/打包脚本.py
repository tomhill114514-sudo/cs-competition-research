# 打包交付成果与支撑它的研究笔记。在仓库根目录运行。
import zipfile, os
N = 'research_notes/国奖开源作品调研与选题决策'
O = '交付成果'
Z = O + '/国奖开源作品调研_交付成果.zip'
if os.path.exists(Z):
    os.remove(Z)
n = 0
with zipfile.ZipFile(Z, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for base in (O, N):
        for d, ds, fs in os.walk(base):
            ds[:] = sorted(x for x in ds if x not in ('第一批原始检索记录', '__pycache__'))
            for f in sorted(fs):
                p = os.path.join(d, f)
                if p != Z and not f.startswith('.'):
                    z.write(p, p); n += 1
with zipfile.ZipFile(Z) as z:
    assert z.testzip() is None
print('打包', n, '个文件', round(os.path.getsize(Z) / 1e6, 2), 'MB')
