# -*- coding: utf-8 -*-
"""Compila TikZ a SVG con el preambulo de la casa, reconstruido."""
import os, re, subprocess, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, 'tools'))

PRE_COMUN = r"""
\definecolor{NebulaNavy}{HTML}{0B1F3A}
\definecolor{NebulaError}{HTML}{B23A48}
\definecolor{NebulaViolet}{HTML}{7952A3}
\definecolor{NebulaCheck}{HTML}{2E7D5B}
\definecolor{NebulaGreen}{HTML}{2E7D5B}
\definecolor{NebulaAmber}{HTML}{B47916}
\definecolor{NebulaGold}{HTML}{CAA544}
\definecolor{NebulaBlue}{HTML}{2A6FB0}
\definecolor{NebulaLight}{HTML}{E4EAF0}
\definecolor{NebulaMuted}{HTML}{6E7E90}
\definecolor{NebulaSoft}{HTML}{E4EAF0}
\definecolor{NebulaBG}{HTML}{F6F8FB}
\definecolor{NebulaAxis}{HTML}{A6A6A6}
\definecolor{NebulaErrorBack}{HTML}{FFF0F2}
\definecolor{NebulaVioletBack}{HTML}{EEE5F5}
\definecolor{NebulaCheckBack}{HTML}{DCEEE3}
\definecolor{NebulaGreenBack}{HTML}{DCEEE3}
\definecolor{NebulaGoldBack}{HTML}{FFF0D4}
\definecolor{NebulaAmberBack}{HTML}{FFF0D4}
\definecolor{NebulaNavyBack}{HTML}{E4EAF0}
\definecolor{NebulaBlueBack}{HTML}{E1ECF7}
\tikzset{
 nbline/.style={NebulaNavy,thick},
 nbdash/.style={NebulaNavy,thick,dashed},
 nbmass/.style={NebulaNavy},
 nbvec/.style={NebulaError,very thick,-{Stealth[length=2mm]}},
 nbvecb/.style={NebulaCheck,very thick,-{Stealth[length=2mm]}},
 nbaxis/.style={NebulaAxis,thick,-{Stealth[length=2mm]}},
 nblabel/.style={NebulaNavy,font=\footnotesize},
 nbangle/.style={NebulaGold,thick},
 nbpoint/.style={circle,fill=NebulaNavy,inner sep=0pt,minimum size=4pt},
 nbink/.style={NebulaNavy,line width=0.9pt},
 nbthin/.style={NebulaNavy,line width=0.6pt},
 nbaux/.style={NebulaGreen,line width=0.7pt,dashed},
 nbauxn/.style={NebulaNavy,line width=0.6pt,dashed},
 nbhi/.style={NebulaViolet,line width=1pt},
 nbser3/.style={NebulaAmber,line width=0.9pt},
 nbres/.style={NebulaGreen,line width=1pt,-{Stealth[length=2.2mm]}},
 ptlabel/.style={NebulaNavy,font=\itshape},
 halo/.style={fill=NebulaBG,inner sep=1pt},
}
\pgfplotsset{
 nbplot/.style={width=12cm,height=7.75cm,axis lines=middle, axis line style={NebulaNavy,-{Stealth[length=2mm]}},
   grid=both, grid style={NebulaMuted!45,very thin}, tick style={NebulaNavy},
   label style={font=\footnotesize}, tick label style={font=\footnotesize},
   xticklabel style={anchor=north,fill=white,inner sep=1.6pt},
   yticklabel style={anchor=east,fill=white,inner sep=1.6pt}, clip=false},
 nbax/.style={width=12cm,height=7.75cm,axis lines=middle, axis line style={NebulaNavy,line width=0.8pt,-{Stealth[length=2mm]}},
   grid=both, grid style={NebulaNavy!9,line width=0.3pt}, tick style={NebulaNavy,thin},
   label style={font=\footnotesize\itshape}, tick label style={font=\scriptsize,text=NebulaMuted},
   clip=false},
 nbcurve/.style={NebulaNavy,very thick},
 nbhicurve/.style={NebulaViolet,line width=1pt},
 nbtanplot/.style={NebulaViolet,line width=1pt},
 nbregion/.style={fill=NebulaGold!18,draw=none},
 nbregion1/.style={fill=NebulaError!18,draw=none},
 nbregion2/.style={fill=NebulaCheck!18,draw=none},
 nbfill/.style={fill=NebulaNavy!7,draw=none},
 nbfillhi/.style={fill=NebulaViolet!14,draw=none},
}
"""

PRE = (r"""\documentclass[tikz,border=20pt,dvisvgm]{standalone}
\usepackage{lmodern}\usepackage{amsmath}\usepackage{amssymb}\usepackage{tikz}
\usepackage{pgfplots}\pgfplotsset{compat=1.17}\usepgfplotslibrary{fillbetween}
\usetikzlibrary{calc,arrows.meta,positioning,patterns,decorations.markings,angles,quotes,backgrounds,matrix}
"""
 + PRE_COMUN +
r"""
\newcommand{\nbgrid}[6][]{%
\begin{tikzpicture}
\begin{axis}[nbplot,width=11.5cm,height=8.2cm,xmin=#2,xmax=#3,ymin=#4,ymax=#5,#1]
#6
\end{axis}\end{tikzpicture}}
\newcommand{\nbinequality}[5]{%
\begin{tikzpicture}
\begin{axis}[nbplot,width=11.5cm,height=7.0cm,xmin=#1,xmax=#2,ymin=#3,ymax=#4,
 xtick distance=1,ytick distance=1]
#5
\end{axis}\end{tikzpicture}}
\newcommand{\nbfuncplot}[7]{%
\begin{tikzpicture}\begin{axis}[nbplot,width=11.5cm,height=7.0cm,
 xmin=#1,xmax=#2,ymin=#3,ymax=#4,xtick distance=#5,ytick distance=#6]
#7
\end{axis}\end{tikzpicture}}
\newcommand{\nbfuncplotlab}[9]{%
\begin{tikzpicture}\begin{axis}[nbplot,width=11.5cm,height=7.0cm,
 xmin=#1,xmax=#2,ymin=#3,ymax=#4,xlabel={#7},ylabel={#8},
 xtick distance=#5,ytick distance=#6]
#9
\end{axis}\end{tikzpicture}}
\newcommand{\nbseg}[2]{\draw[NebulaNavy,very thick] (#1,0) -- (#2,0);}
\newcommand{\nbdot}[2]{\fill[NebulaNavy] (#1,0) circle (2.2pt);
  \node[nblabel,below=4pt] at (#1,0) {#2};}
\newcommand{\nbdotb}[2]{\node[nblabel,NebulaMuted,above=4pt] at (#1,0) {#2};}
\newcommand{\nbnumline}[4]{%
\begin{tikzpicture}[x=3.2cm,y=1cm]
\draw[nbaxis] (#1,0) -- (#2,0);
#4
\end{tikzpicture}}
\begin{document}
""")


MARGEN = 6.0   # el pipeline original dejaba 6pt de aire a cada lado


def normaliza(svg):
    """Deja el SVG en el mismo formato que las figuras ya publicadas: comillas
    dobles, medidas en px (no pt) y viewBox con origen en 0,0."""
    m = re.search(r"<svg[^>]*>", svg)
    cab = m.group(0)
    def num(a):
        mm = re.search(a + r"=['\"]([-\d.]+)(?:pt)?['\"]", cab)
        return float(mm.group(1)) if mm else None
    vb = re.search(r"viewBox=['\"]([^'\"]+)['\"]", cab)
    if not vb:
        return svg.replace("'", '"')
    x0, y0, w, h = [float(z) for z in vb.group(1).split()]
    x0 -= MARGEN; y0 -= MARGEN; w += 2 * MARGEN; h += 2 * MARGEN
    cuerpo = svg[m.end():]
    nueva = ('<svg xmlns="http://www.w3.org/2000/svg" '
             'xmlns:xlink="http://www.w3.org/1999/xlink" '
             f'width="{w:.3f}" height="{h:.3f}" viewBox="0 0 {w:.3f} {h:.3f}">')
    # se traslada todo el contenido para que el origen quede en 0,0
    cuerpo = f'<g transform="translate({-x0:.4f},{-y0:.4f})">' + cuerpo
    i = cuerpo.rindex('</svg>')
    cuerpo = cuerpo[:i] + '</g>' + cuerpo[i:]
    return (nueva + cuerpo).replace("'", '"')


def compila(tikz, dest, wd='/tmp/nbfig'):
    os.makedirs(wd, exist_ok=True)
    for fn in ('f.dvi', 'f.svg', 'f.aux', 'f.log'):
        p = os.path.join(wd, fn)
        if os.path.exists(p):
            try: os.remove(p)
            except OSError: pass
    tex = PRE + tikz + "\n\\end{document}\n"
    open(os.path.join(wd, 'f.tex'), 'w', encoding='utf-8').write(tex)
    env = dict(os.environ)
    env['PATH'] = '/tmp/dsv/root/usr/bin:' + env.get('PATH', '')
    env['LD_LIBRARY_PATH'] = '/tmp/dsv/root/usr/lib/x86_64-linux-gnu:/tmp/dsv/root/usr/lib'
    subprocess.run(['latex', '-interaction=nonstopmode', '-halt-on-error', 'f.tex'],
                   cwd=wd, capture_output=True, text=True, env=env)
    if not os.path.exists(os.path.join(wd, 'f.dvi')):
        log = open(os.path.join(wd, 'f.log'), encoding='utf-8', errors='ignore').read()
        m = re.search(r'\n! .*(?:\n.*){0,6}', log)
        return None, (m.group(0)[:500] if m else log[-500:])
    subprocess.run(['dvisvgm', '--no-fonts=0', 'f.dvi', '-o', 'f.svg'],
                   cwd=wd, capture_output=True, text=True, env=env)
    raw = open(os.path.join(wd, 'f.svg'), encoding='utf-8').read()
    svg = normaliza(raw[raw.index('<svg'):].strip())
    if dest:
        open(dest, 'w', encoding='utf-8').write(svg)
    return svg, None
