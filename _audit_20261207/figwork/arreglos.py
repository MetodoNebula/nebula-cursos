# -*- coding: utf-8 -*-
"""Correcciones de TikZ, una por figura, con el motivo de cada una."""

ARREGLOS = {
 'AS-MD06-2': [
   (r'\node[anchor=west,font=\footnotesize,align=left] at (21.0,-1.5){$= 3\begin{vmatrix} 1 & -5 & 3 \\ 1 & 1 & -2 \\ 1 & -2 & 1 \end{vmatrix}$\\[4pt]$= 3 \cdot 3 = 9$};',
    r'\node[anchor=west,font=\footnotesize] at (21.0,-1.1){$= 3\begin{vmatrix} 1 & -5 & 3 \\ 1 & 1 & -2 \\ 1 & -2 & 1 \end{vmatrix}$};\node[anchor=west,font=\footnotesize] at (21.0,-2.6){$= 3 \cdot 3 = 9$};',
    'align=left secuestraba el \\\\ del vmatrix y apilaba las filas del determinante; '
    'se separa el resultado en su propio nodo para conservar el salto de linea'),
 ],
 'AS-MU05-1': [
   ('below=2pt] at (axis cs:-1.96,0)', 'below=13pt] at (axis cs:-1.96,0)',
    'la etiqueta -z choca con la marca -2 del eje: se baja por debajo de las marcas'),
   ('below=2pt] at (axis cs:1.96,0)', 'below=13pt] at (axis cs:1.96,0)',
    'misma colision en el lado positivo'),
 ],
 'AS-MU07-5': [
   ('below=2pt] at (axis cs:-1.96,0)', 'below=13pt] at (axis cs:-1.96,0)',
    'la etiqueta -1,96 choca con la marca -2 del eje'),
   ('below=2pt] at (axis cs:1.96,0)', 'below=13pt] at (axis cs:1.96,0)',
    'la etiqueta 1,96 choca con la marca 2 del eje'),
 ],
 'AS-PL02-5': [
   ('anchor=north east,xshift=-6pt,yshift=-8pt] at (axis cs:0,0)',
    'anchor=north east,xshift=-11pt,yshift=-15pt] at (axis cs:0,0)',
    'la etiqueta (0,0) se montaba sobre las marcas del origen: se aparta en diagonal'),
 ],
 'AS-MD01-2': [
   (',align=left] at (5.8,2.6)', '] at (5.8,2.6)',
    'align=left secuestraba el \\\\ del vmatrix y aplastaba las dos filas del '
    'determinante una sobre otra'),
 ],
 'AS-MM07-1': [
   ('at (9.1,-0.9) {matriz de adyacencia', 'at (9.1,-2.45) {matriz de adyacencia',
    'el pie de la matriz empezaba en y=-0.9 y se metia dentro de la ultima fila '
    'de digitos (y=-1.4): se baja por debajo del corchete (y=-1.9)'),
 ],
 'AS-MM07-2': [
   ('at (9.1,-0.9) {el elemento', 'at (9.1,-2.45) {el elemento',
    'mismo caso: el pie invadia la ultima fila de la matriz'),
 ],
 'AS-Q04-02-1': [
   ('below=2pt] at (axis cs:3.00,0) {$V_1$}', 'below=13pt] at (axis cs:3.00,0) {$V_1$}',
    'V_1 chocaba con la marca "3" del eje de volumen: se baja por debajo de las marcas'),
   ('below=2pt] at (axis cs:7.00,0) {$V_2$}', 'below=13pt] at (axis cs:7.00,0) {$V_2$}',
    'V_2 chocaba con la marca "7" del eje de volumen'),
 ],
}


def aplica(fig_id, tikz):
    cambios = []
    for viejo, nuevo, motivo in ARREGLOS.get(fig_id, []):
        if viejo not in tikz:
            return None, [f'NO ENCONTRADO: {viejo[:50]}']
        tikz = tikz.replace(viejo, nuevo)
        cambios.append(motivo)
    return tikz, cambios
