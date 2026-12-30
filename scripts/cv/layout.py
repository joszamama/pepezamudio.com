"""Common A4 typography and layout. Measurements in points from the top left."""
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree
from xml.sax.saxutils import escape, quoteattr

from fontTools.ttLib import TTFont as Font
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.svgLib.path import parse_path
from fontTools.pens.reportLabPen import ReportLabPen
from reportlab.graphics.shapes import _renderPath
from structure import ReadingOrder
import re
from reportlab.graphics.shapes import Drawing
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / 'public'
NAME = 'José Antonio Zamudio Amaya'
SITE = 'https://pepezamudio.com'
INK, GRAY, RED, LINE = '#111110', '#555650', '#b93013', '#bec0b9'
W, H = A4
M = 36
R = W-M
WIDTH = R-M
REG, MED, SEMI, BOLD = 'InterBody', 'InterMed', 'InterSemi', 'InterBold'


def fonts():
    for weight, key in [(400, REG), (500, MED), (600, SEMI), (700, BOLD)]:
        font = Font(PUBLIC / 'fonts/inter-latin.woff2')
        instantiateVariableFont(font, {'wght': weight}, inplace=True, updateFontNames=True)
        font.flavor = None
        buf = BytesIO()
        font.save(buf)
        buf.seek(0)
        pdfmetrics.registerFont(TTFont(key, buf))
    pdfmetrics.registerFontFamily(REG, normal=REG, bold=SEMI)


def logo():
    svg = ElementTree.parse(PUBLIC/'favicon.svg').getroot()
    art = Drawing(48, 44)
    art.transform = (1, 0, 0, -1, 0, 44)
    for el in svg:
        pen = ReportLabPen(None)
        parse_path(el.get('d'), pen)
        pen.path.fillColor = HexColor(svg.get('fill'))
        pen.path.strokeColor = None
        pen.path.fillMode = 0
        art.add(pen.path)
    return art


def link(label, url, color=RED, bold=True):
    label = escape(label)
    if bold:
        label = f'<b>{label}</b>'
    return f'<link href={quoteattr(url)} color="{color}">{label}</link>'


def text_width(label, size, face, tracking=0):
    return pdfmetrics.stringWidth(label, face, size) + (len(label)-1)*tracking


class CV:
    def __init__(self, lang, total, folder):
        self.lang,self.total=lang,total
        self.title=self.t('Curriculum vitae','Currículum')
        self.out=folder / f'Pepe-Zamudio-Full-CV-{lang.upper()}.pdf'
        self.buf = BytesIO()
        self.c = Canvas(self.buf, pagesize=A4, invariant=True, lang=lang, initialFontName=REG, pageCompression=1)
        self.order=ReadingOrder(self.c)
        self.mark=self.order.mark
        self.c.setTitle(NAME+' | '+self.title)
        self.c.setAuthor(NAME)
        self.c.setCreator('Pepe Zamudio')
        self.c.setDateFormatter(lambda *_: "D:20261230000000+00'00'")
        self.c.setSubject(self.t('Software testing, AI and security','Pruebas de software, IA y seguridad'))
        self.logo=logo()
        self.number = 0

    def t(self, en, es):
        return es if self.lang == 'es' else en

    def site(self, path='/'):
        return SITE + self.t('', '/es') + path

    def text(self, x, top, value, size=10, face=REG, color=INK, right=False, url=None, track=0, tag=None):
        width = text_width(value, size, face, track)
        if right:
            x -= width
        assert M-0.1 <= x and x+width <= R+.1, (value, x, width)
        baseline = H-top-size*.82
        c = self.c
        with self.mark(tag or ('Link' if url else 'P'),value if url else None):
            c.saveState()
            c.setFillColor(HexColor(color))
            # Keep the header's physical size, with a text size smaller than
            # its baseline advance so extractors separate name and affiliation.
            scale=1.3 if size>30 else 1
            if scale!=1:
                c.scale(scale,scale)
            c.setFont(face,size/scale)
            c.drawString(x/scale,baseline/scale,value,charSpace=track/scale)
            c.restoreState()
            if url:
                c.linkURL(url,(x,baseline-size*.23,x+width,baseline+size*.86),thickness=0)
        return x+width

    def line(self, top, color=LINE, weight=.6, x=M):
        self.c.setLineWidth(weight)
        self.c.setStrokeColor(HexColor(color))
        with self.mark('Artifact'):
            self.c.line(x, H-top, R, H-top)

    def monogram(self, top, width):
        c = self.c
        # Paint the site's vector mark directly. Avoid the unused Times
        # resource created by ReportLab's generic graphics renderer.
        with self.mark('Link','pepezamudio.com'):
            c.saveState()
            c.translate(R-width,H-top-width*44/48)
            c.scale(width/48,width/48)
            c.transform(*self.logo.transform)
            for shape in self.logo.contents:
                path=c.beginPath()
                _renderPath(shape,(path.moveTo,path.lineTo,path.curveTo,path.close))
                c.setFillColor(shape.fillColor)
                c.drawPath(path,stroke=0,fill=1,fillMode=shape.fillMode)
            c.restoreState()
            c.linkURL(self.site(),(R-width,H-top-width*44/48,R,H-top),thickness=0)

    def start(self, title, first=False):
        self.number += 1
        self.items = []
        self.order.page()
        c = self.c
        c.bookmarkPage(str(self.number))
        c.addOutlineEntry(self.t('Profile and experience','Perfil y experiencia') if first else title,str(self.number))
        if first:
            self.monogram(30, 42)
            self.text(M, 28, NAME, 31.7, BOLD, track=-1.52,tag="H1")
            stop = self.text(M, 65, title, 12.15, SEMI, track=-.29)
            assert stop < R-48, title
            contact = [
                ('jose.zamudio [at] cispa.de',None),
                ('pepezamudio.com',self.site()),
                ('Google Scholar','https://scholar.google.es/citations?user=uhmSfGUAAAAJ'),
                ('ORCID','https://orcid.org/0000-0002-5025-7424'),
                ('github.com/joszamama','https://github.com/joszamama'),
                ('LinkedIn','https://www.linkedin.com/in/pepezamudio/'),
            ]
            spacing=(WIDTH-sum(text_width(s,9.55,MED) for s,u in contact))/(len(contact)-1)
            assert spacing>6
            x=M
            for i,(s,u) in enumerate(contact):
                if i:
                    self.text(x-(spacing+text_width('·',9.55,MED))/2,89,'·',9.55,MED,GRAY,tag='Artifact')
                x=self.text(x,89,s,9.55,MED,RED if u else GRAY,url=u)+spacing
            self.top = 101
        else:
            self.monogram(28,27)
            self.text(M,29,NAME,10.6,SEMI,GRAY,track=-.22,tag='Artifact')
            end = self.text(M,47,title,24.8,BOLD,track=-1.07,tag='H2')
            assert end <= R-32
            self.top = 73

    def section(self, label, caption='', url=None):
        def draw(y):
            self.line(y, INK, 1.18)
            end = self.text(M,y+8,label,16.3,BOLD,track=-.68,tag='H2' if self.number==1 else 'H3')
            if caption:
                cap_width=text_width(caption,9.45,MED)
                assert end+10 < R-cap_width, (label, caption)
                self.text(R,y+13,caption,9.45,MED,RED if url else GRAY,True,url)
        self.items.append((25,8,1.55,draw))

    @staticmethod
    def para(text,width,size,leading,face=REG,color=INK):
        p = Paragraph(text,ParagraphStyle('cv',fontName=face,fontSize=size,leading=leading,
                      textColor=HexColor(color),splitLongWords=False,allowWidows=0,
                      spaceBefore=0,spaceAfter=0))
        _,height = p.wrap(width,H)
        # Pull words back from earlier lines when a paragraph ends with a
        # very short line. Preserve the line count and explicit breaks.
        if width>250 and height>leading and '<br' not in text:
            def last_length(paragraph):
                line=paragraph.blPara.lines[-1]
                extra=line[0] if isinstance(line, tuple) else line.extraSpace
                return paragraph.width-extra
            for scale in [.97, .94, .91, .88, .85]:
                if last_length(p)>=width*.26:
                    break
                candidate=Paragraph(text,p.style)
                _,new_height=candidate.wrap(width*scale,H)
                if new_height>height:
                    break
                if last_length(candidate)>last_length(p):
                    p=candidate
        if p.minWidth()>width+0.1:
            raise ValueError(f'Text wider than column: {text}')
        return p, height

    def paragraph(self,para,x,base):
        # A visual soft wrap has no space in ReportLab's text stream. Retain
        # the word boundary for readers following the PDF structure tree.
        start=len(self.c._code)
        para.drawOn(self.c,x,base)
        for i in range(start,len(self.c._code)):
            self.c._code[i]=re.sub(r'\) Tj T\*(?! ET)',r' ) Tj T*',self.c._code[i])

    def body(self, text, size=10.6, lead=1.35, gap=3, weight=1, color=INK, face=REG):
        p,h = self.para(text, WIDTH, size, size*lead, face, color)
        def draw(y):
            with self.mark('P'):
                self.paragraph(p,M,H-y-h)
        self.items.append((h,gap,weight,draw))

    def row(self, label, body, note='', url=None, *, left=109, size=10.4, lead=1.34,
            gap=3, weight=1, rule=False, label_size=10.5, note_size=9.0, sub='', title=''):
        """One record in the same reading order as the website's labeled rows."""
        left_parts, right_parts = [], []
        for items, width, parts in [
            (left_parts,left-10,[(escape(label),label_size,SEMI,RED if url else INK),
                                (escape(note),note_size,REG,GRAY)]),
            (right_parts,WIDTH-left,[(title,size+.55,SEMI,INK),(body,size,REG,INK),(sub,size-.55,REG,GRAY)])
        ]:
            for copy,sz,font,color in parts:
                if copy:
                    items.append(self.para(copy,width,sz,sz*lead,font,color))
        def height(parts):
            return sum(h for p,h in parts)+max(0,len(parts)-1)*1.8
        h=max(height(left_parts),height(right_parts))
        def draw(y):
            if rule:
                self.line(y-4)
            for x,parts in [(M,left_parts),(M+left,right_parts)]:
                base = y
                for index,(para,extent) in enumerate(parts):
                    base += extent
                    hot=(x==M and index==0 and url)
                    with self.mark('Link' if hot else 'P',label if hot else None):
                        self.paragraph(para,x,H-base)
                        if hot:
                            self.c.linkURL(url,(M,H-base,M+left-7,H-y),thickness=0)
                    base += 1.8
        self.items.append((h,max(gap,7) if rule else gap,weight,draw))

    def end(self):
        bottom = H-58 if self.total>1 else H-33
        margin = bottom-self.top-sum(h+gap for h,gap,_,_ in self.items)
        stretch = margin/sum(w for _,_,w,_ in self.items)
        print(self.out.stem,self.number, 'available space',round(margin,1),'spacing',round(stretch,2))
        if margin < 0:
            raise ValueError(f'Page too long by {-margin:.1f} pts')
        y=self.top
        for height,gap,weight,draw in self.items:
            y += gap+min(stretch,13)*weight
            draw(y)
            y += height
        if self.total>1:
            self.line(H-44)
            self.text(M,H-35,'pepezamudio.com',9.4,MED,RED,url=self.site())
            self.text(M+110,H-35,self.title+'   /   '+self.t('December 2026','Diciembre de 2026'),9.4,REG,GRAY,tag='Artifact')
            self.text(R,H-35,self.t(f'Page {self.number} of {self.total}',f'Página {self.number} de {self.total}'),9.4,SEMI,INK,True,tag='Artifact')
        self.c.showPage()

    def save(self):
        assert self.number == self.total
        self.c.save()
        self.order.write(self.buf,self.out)
