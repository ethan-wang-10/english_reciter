"""Print layouts for the grade-four unit assessment. Diagrams also serve the online paper."""
from math import cos, radians, sin, sqrt
from pathlib import Path

from reportlab.graphics import renderPDF, renderSVG
from reportlab.graphics.shapes import Circle, Drawing, Line, PolyLine, Rect, String
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from build_grade4_final_materials import CONTENT_WIDTH as WIDTH, MARGIN, PAGE_HEIGHT as H, PAGE_WIDTH as W, p

INK = colors.HexColor('#15384D')
BLUE = colors.HexColor('#0E608F')
TEAL = colors.HexColor('#087066')
PALE = colors.HexColor('#EDF6FA')
RULE = colors.HexColor('#C0D3DF')
ORANGE = colors.HexColor('#B14B14')


def figures():
    strip = Drawing(244, 31)
    for i in range(8):
        strip.add(Rect(2 + i * 30, 2, 30, 27, strokeColor=INK,
                       fillColor=colors.HexColor('#68B4DC') if i in (0, 1, 4) else colors.white))

    def point(degree, r):
        a = radians(degree)
        return x + r * cos(a), y + r * sin(a)

    def ray(d, a, r, color=INK):
        d.add(Line(x, y, *point(a, r), strokeColor=color, strokeWidth=1.8))

    def arc(d, r, start, end, color):
        coords = [n for angle in range(start, end+1) for n in point(angle, r)]
        d.add(PolyLine(coords, strokeColor=color, strokeWidth=1.2))

    def label(d, a, r, name, color=INK, size=10):
        u, v = point(a, r)
        d.add(String(u, v - size / 3, str(name), fontName='Helvetica-Bold', fontSize=size,
                     fillColor=color, textAnchor='middle'))

    dial = Drawing(344, 181)
    x, y = 172, 22
    arc(dial, 151, 0, 180, BLUE)
    for a in range(181):
        length = 11 if a % 10 == 0 else 7 if a % 5 == 0 else 3
        dial.add(Line(*point(a, 151), *point(a, 151 - length), strokeColor=BLUE, strokeWidth=.65))
    for a in range(0, 181, 15):
        label(dial, a if a not in [0, 180] else (4 if a == 0 else 176), 130, 180 - a, BLUE)
        label(dial, a if a not in [0, 180] else (5 if a == 0 else 175), 111, a, INK)
    dial.add(Line(21, y, x, y, strokeColor=BLUE))
    ray(dial, 0, 155, ORANGE)
    # Break the ray over the two rows of numerals so both readings stay legible.
    ray(dial, 60, 101, ORANGE)
    dial.add(Line(*point(60, 138), *point(60, 163), strokeColor=ORANGE, strokeWidth=1.8))
    dial.add(Circle(x, y, 2.7, fillColor=INK, strokeColor=INK))
    for a, r, name in [(270, 12, 'O'), (0, 164, 'A'), (60, 174, 'B')]:
        label(dial, a, r, name, INK, 12)

    cross = Drawing(286, 128)
    x, y = 143, 17
    for a, length, name in [(180, 122, 'A'), (123, 110, 'C'), (68, 110, 'D'), (0, 122, 'B')]:
        ray(cross, a, length)
        label(cross, a, length + 10, name, INK, 12)
    label(cross, 270, 10, 'O', INK, 12)
    arc(cross, 80, 68, 180, BLUE)
    arc(cross, 50, 0, 123, ORANGE)
    label(cross, 151, 98, '112°', BLUE, 12)
    label(cross, 32, 68, '123°', ORANGE, 12)
    triangle = Drawing(7 * cm + 40, 126)
    # AC is the base. Three given lengths determine the projection of B on AC.
    projection = (4**2 + 7**2 - 5**2) / (2 * 7)
    x, y = 20 + projection * cm, 24 + sqrt(4**2 - projection**2) * cm
    triangle.add(PolyLine([20, 24, x, y, 20 + 7 * cm, 24, 20, 24], strokeColor=INK, strokeWidth=1.2))
    for u, v, name in [(10, 17, 'A'), (x, y+6, 'B'), (29+7*cm, 17, 'C'),
                       (x/2-2, 61, '4 cm'), ((x+20+7*cm)/2+21, 63, '5 cm'), (20+3.5*cm, 8, '7 cm')]:
        triangle.add(String(u, v, name, fontName='Helvetica-Bold', fontSize=11, fillColor=BLUE, textAnchor='middle'))
    return {'math-g4-u47-strip.svg': strip, 'math-g4-u47-protractor.svg': dial,
            'math-g4-u47-triangle.svg': triangle, 'math-g4-u47-overlap.svg': cross}


class Paper:
    def __init__(self, dest, title, drawings):
        self.c = canvas.Canvas(str(dest), pagesize=(W, H), invariant=True)
        self.c.setTitle(title)
        self.c.setAuthor('Itorange')
        self.drawings = drawings

    def text(self, x, top, text, size=11, bold=False, color=INK, right=False):
        self.c.setFillColor(color)
        self.c.setFont('ReviewCNBold' if bold else 'ReviewCN', size)
        draw = self.c.drawRightString if right else self.c.drawString
        draw(x, H - top, text)

    def paragraph(self, x, top, text, width=WIDTH, size=11, bold=False, color=INK, leading=None):
        style = ParagraphStyle('unit', fontName='ReviewCN', wordWrap='CJK', fontSize=size,
                               leading=leading or size * 1.52, textColor=color)
        para = p(text, style, bold)
        _, height = para.wrap(width - 3, H)
        para.drawOn(self.c, x, H - top - height)
        return top + height

    def rule(self, top, x=MARGIN, width=WIDTH, shade=RULE):
        self.c.setStrokeColor(shade)
        self.c.setLineWidth(.6)
        self.c.line(x, H - top, x + width, H - top)

    def page(self, kind, title, meta):
        self.text(MARGIN, 36, '上海四年级上册数学   /   2026 秋新版   /   第 4-7 单元', 10, True, BLUE)
        self.text(W-MARGIN, 36, kind, 10, True, TEAL, True)
        self.rule(47, shade=BLUE)
        self.text(MARGIN, 79, title, 20, True)
        self.text(W-MARGIN, 78, meta, 10, True, TEAL, True)

    def footer(self, bottom, number, note):
        assert bottom <= H - 54, (number, bottom, H - 54)
        self.rule(H - 41)
        self.text(MARGIN, H - 25, note, 9, False, BLUE)
        self.text(W - MARGIN, H - 25, number, 9, True, BLUE, True)
        self.c.showPage()

    def tag(self, top, text):
        self.c.setFillColor(PALE)
        self.c.rect(MARGIN, H - top - 25, WIDTH, 25, fill=1, stroke=0)
        self.text(MARGIN + 9, top + 17, text, 11, True, BLUE)
        return top + 33

    def diagram(self, question, x, top, width):
        drawing = self.drawings[Path(question['diagram_url']).name]
        scale = width / drawing.width
        self.c.saveState()
        self.c.translate(x, H - top - drawing.height * scale)
        self.c.scale(scale, scale)
        renderPDF.draw(drawing, self.c, 0, 0)
        self.c.restoreState()
        return top + drawing.height * scale

    def blanks(self, q, x, top, width):
        values = [f"{f['label']} ________ {f.get('unit', '')}".strip() for f in q['fields']]
        if len(values) == 3:
            top = self.paragraph(x, top, '　 '.join(values[:2]), width, size=10, color=BLUE)
            return self.paragraph(x, top, values[2], width, size=10, color=BLUE)
        return self.paragraph(x, top, '　　  '.join(values), width, size=10, color=BLUE)

    def questions(self, data):
        qs = data['questions']
        self.page('学生卷', '第 4-7 单元综合练习', '满分 100 分    建议 50 分钟')
        self.text(MARGIN, 107, '班级 ______________      姓名 ______________      日期 ______________', 11)
        top = self.tag(121, '一、选择题     每题只有一个正确答案，每题 2 分，共 16 分')
        for i, q in enumerate(qs[:8], 1):
            start = top
            top = self.paragraph(MARGIN, top, f"{i}.  {q['prompt']}  （       ）", bold=True) + 3
            for row in range(2):
                ends = []
                for col in range(2):
                    j = row * 2 + col
                    text = f"{chr(65+j)}.  {q['options'][j]['text']}"
                    ends.append(self.paragraph(MARGIN + 13 + col*WIDTH/2, top, text, WIDTH/2 - 15, size=10.5))
                top = max(ends) + 2
            top = max(start + 74, top + 8)
        self.footer(top, '学生卷   1 / 6', '分数可写成 a/b，不要求约分。第5、6页另有动手任务，不计入笔试时间和分数。')
        self.page('学生卷', '二、填空题', '每题 2 分    共 24 分')
        top = 100
        for i, q in enumerate(qs[8:20], 9):
            col = {15: 309, 20: 231}.get(i, WIDTH)
            end = self.paragraph(MARGIN, top, f"{i}.  {q['prompt']}", col, size=10.8, bold=True)
            end = self.blanks(q, MARGIN + 18, end + 4, col - 18)
            if q.get('diagram_url'):
                end = max(end, self.diagram(q, MARGIN+col+5, top, WIDTH-col-5))
            top = end + 11
        self.footer(top, '学生卷   2 / 6', '留意数位、计数单位和题目指定的单位。')
        self.page('学生卷', '三、计算题', '每题 5 分    共 40 分')
        for i, q in enumerate(qs[20:28]):
            col, row = i % 2, i // 2
            x, y = MARGIN + col*(WIDTH/2 + 6), 107 + row * 170
            width = WIDTH/2 - 12
            end = self.paragraph(x, y, f"{21+i}.  {q['prompt']}", width, bold=True)
            end = self.blanks(q, x, end+6, width)
            assert end <= y + 105
            self.rule(y+118, x, width)
            self.rule(y+149, x, width)
        self.footer(y + 149, '学生卷   3 / 6', '写下计算过程，注意验算。第28题的三角形见第6页。')
        self.page('学生卷', '四、应用题', '每题 5 分    共 10 分')
        top = 103
        for i, q in enumerate(qs[28:], 29):
            if i == 31:
                top = self.tag(top, '五、思维拓展     每题 5 分，共 10 分')
            col = WIDTH - 195 if i == 32 else WIDTH
            end = self.paragraph(MARGIN, top, f"{i}.  {q['prompt']}", col, bold=True)
            end = self.blanks(q, MARGIN, end+6, col)
            if q.get('diagram_url'):
                end = max(end, self.diagram(q, W-MARGIN-190, top+3, 190))
            for _ in range(3 if i >= 31 else 2):
                end += 27
                self.rule(end)
            top = end + 18
        self.footer(top, '学生卷   4 / 6', '前 30 题为基础练习，共 90 分。最后 2 题为思维拓展，共 10 分。')
        self.activities(data)

    def activities(self, data):
        qs = data['questions']

        def task(top, n, title, extra=''):
            top = self.tag(top, f'第{n}题   {title}')
            return self.paragraph(MARGIN, top, extra + qs[n-1]['activity'])

        self.page('操作纸', '动手试一试（一）', '另纸操作也可以    不计分')
        task(99, 7, '用字母表示线', 'A在左、B在右。')
        for i in range(3):
            for offset, label in [(157, 'A'), (341, 'B')]:
                y = 180 + 40*i
                self.c.setFillColor(INK)
                self.c.circle(MARGIN+offset, H-y, 2, fill=1, stroke=0)
                self.text(MARGIN+offset-4, y+15, label, 10)
        task(291, 19, '圆规画圆', '直径AB长6厘米。')
        task(550, 20, '用量角器画角')
        self.footer(777, '学生卷   5 / 6', '准备直尺、铅笔、圆规和量角器。画好以后，换一个方向量一量。')
        self.page('操作纸', '动手试一试（二）', 'A4 原尺寸打印    不计分')
        task(99, 27, '验证三角形内角和')
        task(268, 28, '把三边移到同一条射线上')
        d = self.drawings['math-g4-u47-triangle.svg']
        renderPDF.draw(d, self.c, (W - d.width) / 2, H-478)
        self.text(MARGIN, 513, '在下方作图。用直尺复核打印比例，图中AC应长7厘米。', 10, False, BLUE)
        task(587, 29, '度量衡小墙报')
        for i, label in enumerate(['分类', '成语与含义', '换算与依据', '资料出处']):
            self.text(MARGIN, 681 + i * 31, label, 10, False, BLUE)
            self.rule(684 + i*31, MARGIN+65, WIDTH-66)
        self.footer(778, '学生卷   6 / 6', '用剪刀时注意安全。图中数据以题目所给边长为准。')

    def points(self, data, section, top, *, compact):
        for i, text in enumerate(section['items'], 1):
            refs = [str(n) for n, q in enumerate(data['questions'], 1)
                    if q['unit'] == section['unit'] and i in q['knowledge_items']]
            self.text(MARGIN, top+11, f'{i:02d}', 10, True, TEAL)
            top = self.paragraph(MARGIN+22, top, f'{text} 〔第{"、".join(refs)}题〕',
                                 WIDTH-22, size=9.5 if compact else 10.5, leading=13.6 if compact else 16)
            top += 3 if compact else 7
        return top

    def keys(self, data):
        for page, section in enumerate(data['knowledge_sections'], 1):
            self.page('参考答案与解析', section['title'], '8 题    共 25 分')
            top = 103
            for i, q in enumerate(data['questions'], 1):
                if q['unit'] != section['unit']:
                    continue
                if q['type'] == 'choice':
                    opt = next(option for option in q['options'] if option['id'] == q['answer'])
                    answer = f"{opt['id'].upper()}. {opt['text']}"
                else:
                    answer = '　 '.join(f"{f['label']} {f['answer']}{f['unit']}（{f['points']}分）" for f in q['fields'])
                self.text(MARGIN, top+11, f'{i:02d}', 10, True, BLUE)
                top = self.paragraph(MARGIN+25, top, answer, WIDTH-25, 10.4, True, BLUE, leading=14)
                top = self.paragraph(MARGIN+25, top+2, q['explanation'], WIDTH-25, 9.8, leading=14) + 5
            top = self.tag(top+3, f"知识点回顾     本单元共 {len(section['items'])} 条")
            top = self.points(data, section, top, compact=True)
            self.footer(top, f'解析   {page} / 6', '按各答题栏分别计分。分数的等值写法均可。动手任务自检见第5页。')
        self.page('操作自检', '动手任务怎么检查', '6 项    不计入笔试分数')
        top = 99
        for n, q in enumerate(data['questions'], 1):
            if 'activity' not in q:
                continue
            top = self.tag(top, f'第{n}题    第{q["unit"]}单元')
            top = self.paragraph(MARGIN, top, q['activity'], size=10, color=BLUE)
            top = self.paragraph(MARGIN, top+3, q['self_check'], size=10.5) + 14
        self.footer(top, '解析   5 / 6', '请结合实际作品检查。自动判分只反映笔试答案。')
        self.coverage(data)

    def coverage(self, data):
        self.page('教参核对表', '第 4-7 单元知识点核对', '13 节    28 项学习内容')
        top = self.paragraph(MARGIN, 97, '依据上海教育出版社五四学制《数学教学参考资料 四年级上册》电子版第10至11页的学习内容表整理。页码指学生教材书页，星号表示该题另有动手任务。', size=10) + 8
        for section in data['knowledge_sections']:
            self.c.setFillColor(PALE)
            self.c.rect(MARGIN, H-top-19, WIDTH, 19, stroke=0, fill=1)
            self.text(MARGIN+5, top+13, section['title'], 10.5, True, BLUE)
            self.text(MARGIN+212, top+13, '教材页码', 10, True, BLUE)
            self.text(MARGIN+312, top+13, '对应题号', 10, True, BLUE)
            top += 21
            for i, item in enumerate(section['items'], 1):
                name, _, rest = item.partition('（教材第')
                pages = rest.split('页）')[0]
                refs = [str(n) + ('*' if 'activity' in q else '') for n, q in enumerate(data['questions'], 1)
                        if q['unit'] == section['unit'] and i in q['knowledge_items']]
                assert pages and refs
                self.text(MARGIN+5, top+11, name, 10)
                self.text(MARGIN+212, top+11, pages, 10, False, TEAL)
                self.text(MARGIN+312, top+11, '、'.join(refs), 10)
                top += 17
        top = self.paragraph(MARGIN, top+11, '核对范围包括第4、5、6、7单元的学习内容，以及教参电子版第86、107、119、153页列出的单元目标。作品、讲解和合作过程由学生、家长或教师结合实际表现评价。', size=9.5)
        self.footer(top, '解析   6 / 6', '资料来源    上海教育出版社教师专业发展知识服务平台教材网    www.iseph.com')

    def booklet(self, data):
        units = data['knowledge_sections']
        for page, sections in enumerate([units[:2], units[2:3], units[3:]], 1):
            self.page('知识点梳理', '第 4-7 单元知识点回顾', '共 28 条')
            top = 98
            for section in sections:
                top = self.tag(top, section['title'])
                top = self.points(data, section, top, compact=False) + 12
            self.footer(top, f'知识点   {page} / 3', '每条知识点标有教材页码和单元练习对应题号。')


def build_units(data, paper, knowledge, output, static):
    drawings = figures()
    for name, drawing in drawings.items():
        renderSVG.drawToFile(drawing, str(static / name))
    for meta, parts in [(paper, ('questions', 'keys')), (knowledge, ('booklet',))]:
        target = static / Path(meta['pdf_url']).name
        doc = Paper(target, meta['title'], drawings)
        for part in parts:
            getattr(doc, part)(data)
        doc.c.save()
        target.chmod(0o644)
    for part, suffix in [('questions', '学生卷'), ('keys', '答案与知识点')]:
        dest = output / f'上海四年级上册数学_第4-7单元_{suffix}.pdf'
        doc = Paper(dest, f"{paper['title']} · {suffix}", drawings)
        getattr(doc, part)(data)
        doc.c.save()
        print(dest.name)
