import json,os,subprocess,re,math,sys
PRE=r"""\documentclass[tikz,border=14pt]{standalone}
\usepackage{lmodern}\usepackage{amsmath}\usepackage{amssymb}\usepackage{tikz}\usepackage{pgfplots}\pgfplotsset{compat=1.17}
\usetikzlibrary{calc,arrows.meta,positioning,patterns,decorations.markings,angles,quotes}
\definecolor{NebulaNavy}{HTML}{0B1F3A}
\definecolor{NebulaError}{HTML}{7952A3}
\definecolor{NebulaCheck}{HTML}{2E7D5B}
\definecolor{NebulaAmber}{HTML}{B47916}
\definecolor{NebulaGold}{HTML}{B77916}
\definecolor{NebulaLight}{HTML}{E4EAF0}
\definecolor{NebulaMuted}{HTML}{6E7E90}
\definecolor{NebulaSoft}{HTML}{E4EAF0}
\definecolor{NebulaBG}{HTML}{F6F8FB}
\tikzset{
 nbline/.style={NebulaNavy,thick},
 nbdash/.style={NebulaNavy,thick,dashed},
 nbmass/.style={NebulaNavy},
 nbvec/.style={NebulaError,very thick,-{Stealth[length=2mm]}},
 nbvecb/.style={NebulaCheck,very thick,-{Stealth[length=2mm]}},
 nbaxis/.style={NebulaNavy,thick,-{Stealth[length=2mm]}},
 nblabel/.style={NebulaNavy},
}
\pgfplotsset{
 nbplot/.style={
   axis lines=middle,
   axis line style={NebulaNavy,-{Stealth[length=2mm]}},
   grid=both, grid style={NebulaMuted!45,very thin},
   tick style={NebulaNavy},
   label style={font=\footnotesize},
   tick label style={font=\footnotesize},
   xticklabel style={anchor=north,fill=white,inner sep=1.6pt},
   yticklabel style={anchor=east,fill=white,inner sep=1.6pt},
   clip=false,
 },
 nbcurve/.style={NebulaNavy,very thick},
 nbregion/.style={fill=NebulaGold!18,draw=none},
 nbregion1/.style={fill=NebulaError!18,draw=none},
 nbregion2/.style={fill=NebulaCheck!18,draw=none},
}
\newcommand{\nbfuncplotlab}[9]{%
\pgfmathsetmacro{\nbyzero}{(0-(#3))/((#4)-(#3))}%
\begin{tikzpicture}
\begin{axis}[
  width=11.5cm, height=7.0cm,
  axis lines=middle,
  axis line style={NebulaNavy,-{Stealth[length=2mm]}},
  xmin=#1, xmax=#2, ymin=#3, ymax=#4,
  xlabel={#7}, ylabel={#8},
  xlabel style={at={(axis description cs:1.0,\nbyzero)},anchor=west,font=\small},
  ylabel style={at={(axis description cs:0.0,1.0)},anchor=south,font=\small},
  xtick distance=#5, ytick distance=#6,
  xticklabel style={font=\footnotesize,anchor=north,fill=white,inner sep=1.6pt},
  yticklabel style={font=\footnotesize,anchor=east,fill=white,inner sep=1.6pt},
  grid=both, grid style={NebulaMuted!45,very thin},
  tick style={NebulaNavy},
  clip=false
]
#9
\end{axis}
\end{tikzpicture}%
}
\newcommand{\nbfuncplot}[7]{%
\begin{tikzpicture}
\begin{axis}[
  width=11.5cm, height=7.0cm,
  axis lines=middle,
  axis line style={NebulaNavy,-{Stealth[length=2mm]}},
  xmin=#1, xmax=#2, ymin=#3, ymax=#4,
  xtick distance=#5, ytick distance=#6,
  xticklabel style={font=\footnotesize,anchor=north,fill=white,inner sep=1.6pt},
  yticklabel style={font=\footnotesize,anchor=east,fill=white,inner sep=1.6pt},
  grid=both, grid style={NebulaMuted!45,very thin},
  tick style={NebulaNavy},
  clip=false
]
#7
\end{axis}
\end{tikzpicture}%
}
\newcommand{\nbinequality}[5]{%
\begin{tikzpicture}
\begin{axis}[
  width=11.5cm, height=7.0cm,
  axis lines=middle,
  axis line style={NebulaNavy,-{Stealth[length=2mm]}},
  xmin=#1, xmax=#2, ymin=#3, ymax=#4,
  xtick distance=1, ytick distance=1,
  xticklabel style={font=\footnotesize,anchor=north,fill=white,inner sep=1.6pt},
  yticklabel style={font=\footnotesize,anchor=east,fill=white,inner sep=1.6pt},
  grid=both, grid style={NebulaMuted!45,very thin},
  tick style={NebulaNavy},
  clip=false
]
#5
\end{axis}
\end{tikzpicture}%
}
\begin{document}
"""
def compile_raw(tikz,d):
    tex=PRE+tikz+"\n\\end{document}\n"
    open(os.path.join(d,'f.tex'),'w',encoding='utf-8').write(tex)
    subprocess.run(['latex','-interaction=nonstopmode','-halt-on-error','f.tex'],cwd=d,capture_output=True,text=True)
    if not os.path.exists(os.path.join(d,'f.dvi')):
        log=open(os.path.join(d,'f.log'),encoding='utf-8',errors='ignore').read()
        err=re.search(r'\n! .*(?:\n.*){0,5}',log)
        raise SystemExit('LATEX FAIL: '+(err.group(0)[:600] if err else log[-600:]))
    subprocess.run(['dvisvgm','--no-fonts=0','f.dvi','-o','f.svg'],cwd=d,capture_output=True,text=True)
    raw=open(os.path.join(d,'f.svg'),encoding='utf-8').read()
    svg=raw[raw.index('<svg'):]
    return svg.strip()

if __name__=='__main__':
    job=json.load(open(sys.argv[1],encoding='utf-8'))
    d=job.get('wd','/tmp/nbld'); os.makedirs(d,exist_ok=True)
    for fn in ('f.dvi','f.svg','f.pdf','f.aux'):
        try: os.remove(os.path.join(d,fn))
        except OSError: pass
    svg=compile_raw(job['tikz'],d)
    open(sys.argv[2],'w',encoding='utf-8').write(svg)
    m=re.search(r'width="([\d.]+)" height="([\d.]+)"',svg)
    print('OK size=',m.group(1),m.group(2) if m else '?','len',len(svg))
