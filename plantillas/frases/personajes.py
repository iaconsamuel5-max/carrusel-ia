"""Personajes dibujados a mano (SVG) para la cuenta de frases. Estilo sticker: contorno grueso, colores planos."""
O = 'stroke="#2A1F1A" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'

def persona(pid, x, y, skin, hair, shirt, kind="mujer", s=1.0, mouth="smile"):
    hb = (f'<path d="M-98,-5 Q-104,-118 0,-118 Q104,-118 98,-5 L112,175 Q0,200 -112,175 Z" fill="{hair}" {O}/>'
          if kind == "mujer" else "")
    front = (f'<path d="M-86,-8 Q-84,-102 0,-102 Q74,-102 88,-22 Q36,-66 -18,-50 Q-52,-34 -86,-8Z" fill="{hair}" {O}/>'
             if kind == "mujer" else
             f'<path d="M-87,-12 Q-92,-108 0,-108 Q92,-108 87,-12 Q74,-66 0,-68 Q-74,-66 -87,-12Z" fill="{hair}" {O}/>'
             f'<path d="M-74,18 Q-66,100 0,100 Q66,100 74,18 Q44,64 0,66 Q-44,64 -74,18Z" fill="{hair}" {O}/>')
    m = {"smile": '<path d="M-22,40 Q0,60 22,40" fill="none" ' + O + '/>',
         "flat": '<path d="M-16,46 L16,46" fill="none" ' + O + '/>'}[mouth]
    if kind == "hombre" and mouth == "smile":
        m = '<path d="M-20,44 Q0,58 20,44" fill="none" stroke="#2A1F1A" stroke-width="6" stroke-linecap="round"/>'
    return f'''<g transform="translate({x},{y}) scale({s})"><g id="{pid}">
 <g id="{pid}_body"><path d="M-135,340 Q-135,150 0,142 Q135,150 135,340 Z" fill="{shirt}" {O}/>
 <path d="M-26,90 L-26,150 Q0,168 26,150 L26,90" fill="{skin}" {O}/></g>
 <g id="{pid}_head">{hb}<circle r="86" fill="{skin}" {O}/>
 <g id="{pid}_eyes" style="transform-box:fill-box;transform-origin:center"><ellipse cx="-30" cy="6" rx="8" ry="11" fill="#2A1F1A"/><ellipse cx="30" cy="6" rx="8" ry="11" fill="#2A1F1A"/></g>
 <ellipse cx="-52" cy="32" rx="15" ry="9" fill="#E2574C" opacity=".35"/><ellipse cx="52" cy="32" rx="15" ry="9" fill="#E2574C" opacity=".35"/>
 {m}{front}</g></g></g>'''

def nota(nid, x, y, rot, color, l1, l2):
    return f'''<g transform="translate({x},{y}) rotate({rot})"><g id="{nid}" style="transform-box:fill-box;transform-origin:center">
 <rect x="-120" y="-78" width="240" height="156" rx="8" fill="{color}" {O}/>
 <rect x="-36" y="-92" width="72" height="26" rx="4" fill="#ffffff99"/>
 <text text-anchor="middle" font-family="Cav" font-weight="700" font-size="44" fill="#2A1F1A"><tspan x="0" y="-8">{l1}</tspan><tspan x="0" y="40">{l2}</tspan></text></g></g>'''

JS_BASE = r"""
const cl=v=>Math.max(0,Math.min(1,v)),ez=v=>{v=cl(v);return v*v*(3-2*v)},$=id=>document.getElementById(id);
function T(id,s){const e=$(id);if(e)e.style.transform=s}
function O(id,v){const e=$(id);if(e)e.style.opacity=v}
function blink(pid,t,off){const k=((t+off)%3.3)<0.13?0.1:1;T(pid+'_eyes',`scaleY(${k})`)}
function words(t,n,start){for(let i=0;i<n;i++){const e=ez((t-start-i*0.15)/0.3),el=$('w'+i);el.style.opacity=e;el.style.transform=`translateY(${(1-e)*30}px)`}}
"""
for_ids = ["_head", "_body"]
HEADCSS = "".join(f"[id$='{s}']{{transform-box:fill-box;transform-origin:50% 100%}}" for s in for_ids)
