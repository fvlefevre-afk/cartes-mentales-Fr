"""Morceaux communs des cartes d'écriture (R401…) : places des cadres, lignes d'un plan, mots du temps, cases à cocher."""
import os, sys
__all__ = ['TL', 'TC', 'TR', 'BL', 'BR', 'BAS', 'EX', 'P_', '_e', 'LIGNES', 'TEMPS', 'COCHES']
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, '..')); sys.path.insert(0, D)
from mapgen import TL, TC, TR, BL, BR
from g_cp_ce1 import BAS, EX, P_
_e = lambda t: f'<span class="e">{t}</span>'   # morceau surligné
def LIGNES(L):   # les étapes d'un plan : numéro, nom, question
    return ''.join(f'<div style="display:flex;gap:10px;align-items:center;margin-bottom:11px"><b style="flex:none;width:38px;height:38px;border-radius:50%;background:#1f5fc4;color:#fff;display:grid;place-items:center;font-size:21px">{n}</b><span style="font-size:22px;line-height:1.25"><b style="color:#1f5fc4;font-size:24px">{a}</b><br>{b}</span></div>' for n, a, b in L)
def TEMPS(L):   # à quoi sert le mot → mots
    return ''.join(f'<div style="display:grid;grid-template-columns:124px 1fr;gap:6px;align-items:center;margin-bottom:8px"><b style="color:#b85c00;font-size:20px">{a}</b><span style="background:#fff;border:2px dashed #e67e22;border-radius:12px;padding:9px 8px;font-size:22px">{b}</span></div>' for a, b in L)
def COCHES(L, fs=24):   # « Je relis » : une case par critère
    return f'<div style="font-size:{fs}px;line-height:1.32">' + ''.join(f'<div style="display:flex;gap:9px;margin-bottom:5px"><span style="color:#c62828">☐</span><span>{x}</span></div>' for x in L) + '</div>'
