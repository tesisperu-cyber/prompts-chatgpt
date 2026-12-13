from pathlib import Path
from io import BytesIO
import streamlit as st
from openpyxl import load_workbook
from course import MODULES

BASE=Path(__file__).resolve().parent
URL='https://chatgpt.com/'
MIME='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
st.set_page_config(page_title='PYBOT ACADEMY',page_icon='🎓',layout='wide')
st.markdown('''<style>.block-container{max-width:1100px;padding-top:2rem}.hero{background:#142640;color:#fff;padding:24px;border-radius:16px;border-left:6px solid #31D4DC}.hero h1{margin:0;color:#fff}.hero p{margin:8px 0 0;color:#DCE9F5}</style>''',unsafe_allow_html=True)

def workbook_path(code):
    return BASE/'data'/f'PYBOT_ACADEMY_ChatGPT_{"Capitulo_"+code if code.isdigit() else "Anexo_"+code[1:]}.xlsx'

def safe_text(cell,value):
    # Treat student-provided material as text, never an Excel formula.
    cell.value=str(value or '')
    cell.data_type='s'

def progress(code,activities,quiz):
    wb=load_workbook(workbook_path(code))
    ws=wb['02 Laboratorio']
    for i,(_,_,prompt,_) in enumerate(activities):
        for col,suffix,default in [(4,'prompt',prompt),(5,'response',''),(6,'reflection','')]:
            safe_text(ws.cell(i+4,col),st.session_state.get(f'{code}_{i}_{suffix}',default))
    ws=wb['03 Evaluación']
    for i in range(len(quiz)):
        selected=st.session_state.get(f'{code}_quiz_{i}')
        safe_text(ws.cell(i+4,5),selected or '')
    out=BytesIO(); wb.save(out); return out.getvalue()

with st.sidebar:
    logo=BASE/'assets'/'pybot_academy_logo.svg'
    if logo.exists(): st.image(str(logo),width=160)
    st.title('PYBOT ACADEMY')
    choice=st.selectbox('Ruta de aprendizaje',['Inicio']+[f'{m[0]} · {m[1]}' for m in MODULES])
    st.link_button('Abrir mi ChatGPT ↗',URL,use_container_width=True)
    st.caption('Cuenta personal gratuita o de pago. Sin API. Descarga tus evidencias antes de cerrar la sesión.')

if choice=='Inicio':
    st.markdown('<div class="hero"><h1>PYBOT ACADEMY</h1><p>Ingeniería de prompts con ChatGPT · De principiante a avanzado</p></div>',unsafe_allow_html=True)
    st.write('Aprende a formular, probar y mejorar prompts con tu propia cuenta de ChatGPT.')
    a,b,c=st.columns(3); a.metric('Capítulos',9); b.metric('Anexos',3); c.metric('API','No')
    st.info('Selecciona un módulo en el menú. Lee la teoría, copia el prompt, pruébalo en tu ChatGPT y regresa para registrar la respuesta. Tu progreso es temporal: descarga el Excel con tus evidencias.')
    for level in ['Básico','Intermedio','Avanzado','Anexo']:
        st.subheader(level)
        for code,title,lev,source,theory,activities,quiz in MODULES:
            if lev!=level: continue
            with st.container(border=True):
                a,b=st.columns([3,2]); a.markdown(f'**{code} · {title}**'); a.caption(f'{len(activities)} prácticas · {len(quiz)} preguntas')
                p=workbook_path(code); b.download_button('Descargar Excel',p.read_bytes(),p.name,MIME,key=f'home_{code}')
    st.stop()

code,title,level,source,theory,activities,quiz=next(m for m in MODULES if m[0]==choice.split(' · ')[0])
st.title(f'{code} · {title}'); st.caption(f'Nivel: {level} | {len(activities)} prácticas | {len(quiz)} preguntas')
# Preserve practice state when switching modules/tabs, even when widgets are not rendered.
for i,(_,_,prompt,_) in enumerate(activities):
    for suffix,default in [('prompt',prompt),('response',''),('reflection','')]:
        key=f'{code}_{i}_{suffix}'
        if key not in st.session_state: st.session_state[key]=default
for i in range(len(quiz)):
    key=f'{code}_quiz_{i}'
    if key not in st.session_state: st.session_state[key]=None

def remember(widget,key): st.session_state[key]=st.session_state[widget]

t1,t2,t3,t4=st.tabs(['Teoría','Laboratorio ChatGPT','Evaluación','Excel y evidencias'])
with t1:
    for name,body in theory:
        with st.expander(name,expanded=True): st.write(body)
    st.caption('Base: Anthropic’s Prompt Engineering Interactive Tutorial (Answer Key). Hojas: '+source+'. Adaptación didáctica; ejemplos y evaluaciones complementarios propios.')
with t2:
    st.info('Copia el texto desde el bloque de código. Abre tu propio ChatGPT en otra pestaña. Si hay varios mensajes, envíalos por separado. Sustituye los marcadores antes de probar. No incluyas datos personales sensibles.')
    for i,(name,goal,prompt,criterion) in enumerate(activities):
        with st.expander(name,expanded=i==0):
            st.write(goal); key=f'{code}_{i}_prompt'; widget='_w_'+key
            st.text_area('Mi prompt editable',value=st.session_state[key],height=170,key=widget,on_change=remember,args=(widget,key))
            st.code(st.session_state[key],language=None)
            st.link_button('Abrir mi ChatGPT ↗',URL,use_container_width=True)
            for suffix,label in [('response','Pega la respuesta de ChatGPT'),('reflection','Reflexión: ¿qué mejoraste?')]:
                key=f'{code}_{i}_{suffix}'; widget='_w_'+key
                st.text_area(label,value=st.session_state[key],height=130,key=widget,on_change=remember,args=(widget,key))
            st.markdown('**Criterio de logro:** '+criterion)
with t3:
    for i,(question,a,b,c,correct) in enumerate(quiz):
        key=f'{code}_quiz_{i}'; widget='_w_'+key; choices=['A','B','C']; options={'A':a,'B':b,'C':c}
        st.radio(f'{i+1}. {question}',choices,index=choices.index(st.session_state[key]) if st.session_state[key] in choices else None,format_func=lambda x,opts=options: f'{x}. {opts[x]}',key=widget,on_change=remember,args=(widget,key))
    if st.button('Calificar evaluación',key=f'grade_{code}'):
        score=sum(st.session_state[f'{code}_quiz_{i}']==q[4] for i,q in enumerate(quiz)); st.metric('Puntaje',f'{score}/{len(quiz)}')
        for i,q in enumerate(quiz):
            if st.session_state[f'{code}_quiz_{i}']==q[4]: st.success(f'Pregunta {i+1}: correcta')
            else: st.info(f'Pregunta {i+1}: respuesta correcta {q[4]}. {q[ord(q[4])-64]}')
with t4:
    p=workbook_path(code)
    st.download_button('Descargar Excel del módulo',p.read_bytes(),p.name,MIME,key=f'base_{code}')
    st.download_button('Descargar Excel con mis evidencias',progress(code,activities,quiz),f'PYBOT_Evidencias_{code}.xlsx',MIME,key=f'progress_{code}')
    st.caption('Los datos permanecen en la sesión temporal de Streamlit; no se envían automáticamente a ChatGPT. Conserva tu descarga local.')
