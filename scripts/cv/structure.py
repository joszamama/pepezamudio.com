"""Preserve the visible text and attach a logical reading order to the same glyphs."""
from contextlib import contextmanager
from io import BytesIO

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (
    ArrayObject, BooleanObject, DictionaryObject, NameObject as Name, NumberObject as Num,
    TextStringObject as String,
)


def obj(**values):
    return DictionaryObject({Name('/'+key):value for key,value in values.items()})


class ReadingOrder:
    def __init__(self,canvas):
        self.canvas=canvas
        self.pages=[]

    def page(self):
        self.parts=[]
        self.pages.append(self.parts)

    @contextmanager
    def mark(self,tag,description=None):
        """One MCID per heading or text block, in the same order used to paint it."""
        count=lambda: len(self.canvas._annotationrefs)
        first=count()
        if tag=='Artifact':
            self.canvas.addLiteral('/Artifact BMC')
        else:
            self.canvas.addLiteral(f'/{tag} <</MCID {len(self.parts)}>> BDC')
        yield
        self.canvas.addLiteral('EMC')
        if tag!='Artifact':
            self.parts.append((tag,description,range(first,count())))

    def write(self,stream,path):
        pdf=PdfWriter(clone_from=PdfReader(stream))
        pdf.pdf_header='%PDF-1.7'
        root=obj(Type=Name('/StructTreeRoot'))
        pdf.root_object[Name('/StructTreeRoot')]=pdf._add_object(root)
        pdf.root_object[Name('/MarkInfo')]=obj(Marked=BooleanObject(True))
        pdf.root_object[Name('/ViewerPreferences')]=obj(DisplayDocTitle=BooleanObject(True))
        parents={}
        def element(tag,parent,page=None):
            value=obj(Type=Name('/StructElem'),S=Name('/'+tag),P=parent.indirect_reference,K=ArrayObject())
            if page is not None:
                value[Name('/Pg')]=page.indirect_reference
            ref=pdf._add_object(value)
            parent.setdefault(Name('/K'),ArrayObject()).append(ref)
            return value
        document=element('Document',root)
        next_key=len(self.pages)
        for index,(page,parts) in enumerate(zip(pdf.pages,self.pages,strict=True)):
            page[Name('/StructParents')]=Num(index)
            page[Name('/Tabs')]=Name('/S')
            parents[index]=ArrayObject()
            group=element('Sect',document,page)
            annotations=page.get('/Annots',[])
            used=set()
            for mcid,(tag,description,links) in enumerate(parts):
                node=element(tag,group,page)
                node['/K'].append(Num(mcid))
                parents[index].append(node.indirect_reference)
                if description:
                    node[Name('/Alt')]=String(description)
                for i in links:
                    ref=annotations[i]
                    annot=ref.get_object()
                    label=description or annot['/A']['/URI']
                    annot[Name('/Contents')]=String(label)
                    annot[Name('/StructParent')]=Num(next_key)
                    link=node if tag=='Link' else element('Link',node,page)
                    link['/K'].append(obj(Type=Name('/OBJR'),Obj=ref,Pg=page.indirect_reference))
                    parents[next_key]=link.indirect_reference
                    next_key+=1
                    used.add(i)
            assert used==set(range(len(annotations)))
        nums=ArrayObject()
        for key in sorted(parents):
            nums.extend([Num(key),parents[key]])
        root[Name('/ParentTree')]=pdf._add_object(obj(Nums=nums))
        root[Name('/ParentTreeNextKey')]=Num(next_key)
        with path.open('wb') as out:
            pdf.write(out)
