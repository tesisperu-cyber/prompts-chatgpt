from pathlib import Path
from artifact_tool import Workbook, SpreadsheetFile
from course import MODULES
BASE=Path(__file__).parent

def sheet(wb,name,title,headers,rows,widths,heights=65):
    ws=wb.worksheets.add(name)
    n=len(headers); last=chr(64+n)
    ws.merge_cells(f'A1:{last}1'); ws.get_range('A1').values=[[title]]
    ws.get_range(f'A1:{last}1').format={'fill':'#142640','font':{'bold':True,'color':'#FFFFFF','size':15},'row_height':34,'vertical_alignment':'center'}
    ws.get_range(f'A3:{last}3').values=[headers]
    ws.get_range(f'A3:{last}3').format={'fill':'#087E8B','font':{'bold':True,'color':'#FFFFFF'},'wrap_text':True,'row_height':30,'vertical_alignment':'center'}
    end=3+len(rows)
    ws.get_range(f'A4:{last}{end}').values=rows
    ws.get_range(f'A4:{last}{end}').format.wrap_text=True
    ws.get_range(f'A4:{last}{end}').format.row_height=heights
    for r in range(4,end+1):
        if r%2==0: ws.get_range(f'A{r}:{last}{r}').format.fill='#EFF6FA'
    for i,width in enumerate(widths):
        c=chr(65+i); ws.get_range(f'{c}:{c}').format.column_width=width
    ws.freeze_panes.freeze_rows(3)
    return ws

for code,title,level,source,theory,activities,quiz in MODULES:
    wb=Workbook.create(); full=f'PYBOT ACADEMY | {code} · {title}'
    sheet(wb,'01 Teoría',full,['Concepto','Explicación'],[[a,b] for a,b in theory]+[['Modalidad','Abre https://chatgpt.com/ en otra pestaña con tu propia cuenta. Copia y prueba los prompts. Sin API.'],['Fuente de partida',"Anthropic's Prompt Engineering Interactive Tutorial (Answer Key), hoja(s): "+source],['Nota','Adaptación didáctica al español. Los ejemplos adicionales y las evaluaciones son propios de PYBOT ACADEMY.']], [28,90],57)
    lab=sheet(wb,'02 Laboratorio',full,['Actividad','Consigna','Prompt sugerido','Mi prompt','Respuesta de ChatGPT','Reflexión','Criterio de logro'],[[a,b,c,None,None,None,d] for a,b,c,d in activities],[30,35,65,50,50,45,45],145)
    lab.get_range(f'D4:F{3+len(activities)}').format.fill='#FFF2CC'
    q=sheet(wb,'03 Evaluación',full,['Pregunta','A','B','C','Mi respuesta','Punto'],[[a,b,c,d,None,None] for a,b,c,d,k in quiz],[42,32,32,32,18,14],53)
    q.get_range('E4:E6').format.fill='#FFF2CC'; q.get_range('E4:E6').data_validation={'rule':{'type':'list','values':['A','B','C']}}
    for i,(_,_,_,_,key) in enumerate(quiz,4): q.get_range(f'F{i}').formulas=[[f'=IF(E{i}="","",IF(E{i}=\'{"04 Soluciones"}\'!B{i},1,0))']]
    q.get_range('E8').values=[['Puntaje / 3']]; q.get_range('F8').formulas=[['=SUM(F4:F6)']]
    sheet(wb,'04 Soluciones',full,['Pregunta','Clave','Respuesta correcta'],[[a,k,{'A':b,'B':c,'C':d}[k]] for a,b,c,d,k in quiz],[55,15,65],50)
    file=BASE/'data'/f'PYBOT_ACADEMY_ChatGPT_{"Capitulo_"+code if code.isdigit() else "Anexo_"+code[1:]}.xlsx'
    SpreadsheetFile.export_xlsx(wb).save(str(file))
    if code=='02':
        print(wb.inspect({'kind':'table','range':'03 Evaluación!E3:F8','include':'values,formulas','table_max_rows':6,'table_max_cols':2}).ndjson)
        try: wb.render({'sheet_name':'01 Teoría','range':'A1:B7','scale':1}).save('/mnt/data/pybot_check.png')
        except Exception as exc: print('Render:',exc)
    print(file.name,flush=True)
