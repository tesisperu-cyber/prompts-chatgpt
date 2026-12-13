from pathlib import Path
import streamlit as st
from course import MODULES
from evidence import workbook_path, progress, MIME

BASE=Path(__file__).resolve().parent
st.set_page_config(page_title='PYBOT ACADEMY',page_icon='🎓',layout='wide')
st.markdown('''<style>.block-container{max-width:1450px;padding-top:2rem}.hero{background:#142640;color:#fff;padding:24px;border-radius:16px;border-left:6px solid #31D4DC}.hero h1{margin:0;color:#fff}.hero p{margin:8px 0 0;color:#DCE9F5}</style>''',unsafe_allow_html=True)

def open_chat_window():
    # Only our own static HTML is embedded. ChatGPT is always opened separately.
    html = (BASE / 'assets' / 'chatgpt_window.html').read_text(encoding='utf-8')
    from streamlit.components.v1 import html as component_html
    component_html(html, height=64)



with st.sidebar:
    logo=BASE/'assets'/'pybot_academy_logo.svg'
    if logo.exists(): st.image(str(logo),width=160)
    st.title('PYBOT ACADEMY')
    choice=st.selectbox('Ruta de aprendizaje',['Inicio']+[f'{m[0]} · {m[1]}' for m in MODULES])
    st.caption('Cuenta personal gratuita o de pago. Sin API. Descarga tus evidencias antes de cerrar la sesión.')

if choice=='Inicio':
    st.markdown('<div class="hero"><h1>PYBOT ACADEMY</h1><p>Ingeniería de prompts con ChatGPT · De principiante a avanzado</p></div>',unsafe_allow_html=True)
    st.write('Aprende a formular, probar y mejorar prompts con tu propia cuenta de ChatGPT.')
    a,b,c=st.columns(3); a.metric('Capítulos',9); b.metric('Anexos',3); c.metric('API','No')
    st.info('Selecciona un módulo en el menú. Lee la teoría, abre tu ChatGPT en una ventana independiente, copia los prompts de la clase o escribe tus propios prompts directamente en ChatGPT. Si deseas, registra y compara tus respuestas. Tu progreso es temporal: descarga el Excel con tus evidencias.')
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
    for suffix,default in [('prompt',prompt),('response',''),('improved',''),('response2',''),('reflection','')]:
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
def edit_area(label, key, height=150):
    widget = '_w_' + key
    if widget not in st.session_state:
        st.session_state[widget] = st.session_state[key]
    return st.text_area(label, height=height, key=widget,
                        on_change=remember, args=(widget, key))


def seed_improved(prefix):
    value = st.session_state[prefix+'prompt']
    st.session_state[prefix+'improved'] = value
    st.session_state['_w_'+prefix+'improved'] = value


with t2:
    st.subheader('Laboratorio de práctica libre con ChatGPT')
    st.info('Trabaja con tu cuenta personal de ChatGPT, gratuita o de pago. Abre ChatGPT en una ventana independiente. Copia un prompt de la clase o escribe uno propio directamente en el chat. Si deseas registrar tus evidencias, usa los campos opcionales de esta página. No se envían mensajes automáticamente ni se solicitan claves.')
    left, right = st.columns([3, 2])
    with left:
        st.markdown('**1. Elige una práctica**')
        indices = list(range(len(activities)))
        selection = f'{code}_activity'
        if selection not in st.session_state:
            st.session_state[selection] = 0
        widget = '_w_'+selection
        if widget not in st.session_state:
            st.session_state[widget] = st.session_state[selection]
        i = st.selectbox('Actividad del módulo', indices,
                         format_func=lambda j: activities[j][0], key=widget,
                         on_change=remember, args=(widget, selection))
        name, goal, prompt, criterion = activities[i]
        prefix = f'{code}_{i}_'
        st.markdown('**Consigna**')
        st.write(goal)
        with st.expander('Ver prompt sugerido', expanded=False):
            st.code(prompt, language=None)
    with right:
        with st.container(border=True):
            st.markdown('**2. Abre tu ChatGPT personal**')
            st.caption('Ventana independiente · Sin API · Tu propia sesión')
            open_chat_window()
            st.caption('Escribe libremente en el cuadro de mensajes de tu ChatGPT o pega un prompt de la clase. Si tu navegador bloquea la apertura, permite ventanas emergentes para esta página. En Windows puedes colocar ambas ventanas lado a lado con Win + ← / →.')
    st.divider()
    st.markdown('**Registro opcional de prácticas y evidencias**')
    st.caption('No necesitas rellenar estos campos para conversar con ChatGPT. Puedes usarlos si quieres guardar una comparación de tus resultados.')
    a,b = st.columns(2)
    with a:
        with st.container(border=True):
            st.subheader('Versión 1 · Prompt inicial')
            edit_area('Escribe o modifica tu prompt inicial',prefix+'prompt',180)
            st.caption('Copia con el icono del bloque inferior y pega en tu ChatGPT.')
            st.code(st.session_state[prefix+'prompt'], language=None)
            edit_area('Pega la primera respuesta de ChatGPT',prefix+'response',200)
    with b:
        with st.container(border=True):
            st.subheader('Versión 2 · Prompt mejorado')
            st.button('Partir del prompt inicial', key=prefix+'seed', on_click=seed_improved, args=(prefix,), help='Copia la versión inicial al editor de la versión 2; reemplaza lo que hayas escrito allí.')
            edit_area('Escribe tu prompt mejorado',prefix+'improved',180)
            st.caption('Copia y prueba la nueva versión. Usa un chat nuevo si quieres comparar en igualdad de condiciones.')
            st.code(st.session_state[prefix+'improved'], language=None)
            edit_area('Pega la segunda respuesta de ChatGPT',prefix+'response2',200)
    st.markdown('**3. Compara y reflexiona**')
    st.markdown('**Criterio de logro:** '+criterion)
    edit_area('¿Qué cambiaste, qué resultado mejoró y qué falta verificar?',prefix+'reflection',140)
    if st.session_state[prefix+'response'] and st.session_state[prefix+'response2']:
        st.success('Las dos respuestas están registradas. Revisa el criterio de logro antes de concluir.')
    st.caption('Si el ejercicio tiene varios mensajes, envíalos por separado. No pegues información sensible. Descarga las evidencias antes de cerrar o recargar la página.')
    st.download_button('Descargar mis prácticas del módulo',progress(code,activities,quiz,st.session_state),f'PYBOT_Evidencias_{code}.xlsx',MIME,key=f'lab_export_{code}')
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
    st.download_button('Descargar Excel con mis evidencias',progress(code,activities,quiz,st.session_state),f'PYBOT_Evidencias_{code}.xlsx',MIME,key=f'progress_{code}')
    st.caption('La descarga de evidencias incluye la hoja 05 Comparación con ambas versiones. Los datos permanecen en la sesión temporal de Streamlit; no se envían automáticamente a ChatGPT. Conserva tu descarga local.')
