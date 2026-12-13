"""Export the student's two attempts without altering the base course files."""
from io import BytesIO
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE

BASE = Path(__file__).resolve().parent
MIME = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'


def workbook_path(code):
    name = 'Capitulo_' + code if code.isdigit() else 'Anexo_' + code[1:]
    return BASE / 'data' / f'PYBOT_ACADEMY_ChatGPT_{name}.xlsx'


def safe_text(cell, value):
    cell.value = ILLEGAL_CHARACTERS_RE.sub('', str(value or ''))[:32767]
    cell.data_type = 's'


def progress(code, activities, quiz, state):
    wb = load_workbook(workbook_path(code))
    ws = wb['02 Laboratorio']
    comparison = wb.create_sheet('05 Comparación')
    comparison.append(['Actividad', 'Prompt inicial', 'Respuesta inicial', 'Prompt mejorado', 'Respuesta mejorada', 'Reflexión', 'Criterio de logro'])
    for i, (name, _, prompt, criterion) in enumerate(activities):
        prefix = f'{code}_{i}_'
        initial = state.get(prefix+'prompt', prompt)
        response = state.get(prefix+'response', '')
        improved = state.get(prefix+'improved', '')
        response2 = state.get(prefix+'response2', '')
        reflection = state.get(prefix+'reflection', '')
        for col, value in [(4, improved or initial), (5, response2 if improved else response), (6, reflection)]:
            safe_text(ws.cell(i+4, col), value)
        for col, value in enumerate([name, initial, response, improved, response2, reflection, criterion], 1):
            safe_text(comparison.cell(i+2, col), value)
    ws = wb['03 Evaluación']
    for i in range(len(quiz)):
        safe_text(ws.cell(i+4, 5), state.get(f'{code}_quiz_{i}'))
    comparison.freeze_panes = 'B2'
    comparison.auto_filter.ref = comparison.dimensions
    for col, width in zip('ABCDEFG', [27, 43, 43, 43, 43, 38, 37]):
        comparison.column_dimensions[col].width = width
    comparison.row_dimensions[1].height = 30
    for cell in comparison[1]:
        cell.fill = PatternFill('solid', fgColor='142640')
        cell.font = Font(color='FFFFFF', bold=True)
        cell.alignment = Alignment(vertical='center', wrap_text=True)
    for row in comparison.iter_rows(min_row=2):
        comparison.row_dimensions[row[0].row].height = 130
        for cell in row:
            cell.alignment = Alignment(vertical='top', wrap_text=True)
            cell.fill = PatternFill('solid', fgColor='F1F6FA' if cell.row % 2 == 0 else 'FFFFFF')
    out = BytesIO()
    wb.save(out)
    return out.getvalue()
