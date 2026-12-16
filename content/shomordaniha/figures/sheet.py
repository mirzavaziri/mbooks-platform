import os,sys
F=os.path.dirname(os.path.abspath(__file__))+'/'
for l in('fa','en'):
    h='<meta charset=utf8><body style="margin:6px;font:11px sans-serif;display:flex;flex-wrap:wrap;gap:8px;width:1330px">'+''.join(f'<div style="width:322px">{n}<br><img style="max-width:100%;box-sizing:border-box;padding:6px;background:#fbf8f1" src="{F}{l}/{n}"></div>' for n in sorted(os.listdir(F+l)))
    open(f'{sys.argv[1]}/figs-{l}.html','w').write(h)
