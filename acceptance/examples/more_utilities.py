"""Small deterministic operations. No network, shell, or dynamic imports from input."""
import csv
import difflib
import io
import re
import unicodedata
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation, localcontext
from urllib.parse import urlsplit, urlunsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from xml.etree.ElementTree import ParseError

import phonenumbers
from defusedxml import ElementTree
from defusedxml.common import DefusedXmlException
from markdown_it import MarkdownIt


def xml_node(node, depth=0):
    if depth > 40:
        raise ValueError('depth')
    return {'tag': node.tag, 'attributes': dict(node.attrib), 'text': node.text or '',
            'children': [xml_node(child, depth+1) for child in node], 'tail': node.tail or ''}


def convert_time(x):
    source = ZoneInfo(x['from'])
    target = ZoneInfo(x['to'])
    dt = datetime.fromisoformat(x['local'])
    if dt.tzinfo or 'T' not in x['local']:
        return {'reject': 'local_time_required'}
    instants = set()
    for fold in (0, 1):
        utc = dt.replace(tzinfo=source, fold=fold).astimezone(timezone.utc)
        if utc.astimezone(source).replace(tzinfo=None) == dt:
            instants.add(utc)
    if len(instants) != 1:
        return {'reject': 'ambiguous' if instants else 'nonexistent'}
    return instants.pop().astimezone(target).isoformat()


UNITS = {
    'in': ('length','25.4'), 'ft': ('length','304.8'), 'mm': ('length','1'),
    'cm': ('length','10'), 'm': ('length','1000'), 'km': ('length','1000000'),
    'mi': ('length','1609344'), 'g': ('mass','1'), 'kg': ('mass','1000'),
    'lb': ('mass','453.59237'), 'oz': ('mass','28.349523125'),
    's': ('duration','1'), 'min': ('duration','60'), 'h': ('duration','3600')
}


def convert_unit(x):
    a,b = UNITS[x['from']], UNITS[x['to']]
    if a[0] != b[0] or not re.fullmatch(r'[+-]?[0-9]{1,18}(?:\.[0-9]{1,12})?',str(x['value'])):
        return {'reject':'unit_or_number'}
    with localcontext() as ctx:
        ctx.prec = 40
        value = Decimal(str(x['value'])) * Decimal(a[1]) / Decimal(b[1])
        return format(value.normalize(), 'f')


def clean(x):
    if not isinstance(x,str):
        raise TypeError()
    return ' '.join(unicodedata.normalize('NFC',x).split())


def url(x):
    if not isinstance(x,str) or re.search(r'[\s\\\x00-\x1f\x7f]',x):
        raise ValueError()
    p = urlsplit(x)
    if p.scheme not in ('https','http') or not p.hostname or p.username is not None:
        raise ValueError()
    host = p.hostname.lower()
    if ':' in host:
        host = '[' + host + ']'
    if p.port is not None and (p.scheme,p.port) not in [('https',443),('http',80)]:
        host += ':' + str(p.port)
    return urlunsplit((p.scheme,host,p.path or '/',p.query,''))


def tables(x):
    if x['delimiter'] not in [',','\t','|']:
        raise ValueError()
    rows = csv.reader(io.StringIO(x['text'],newline=''),delimiter=x['delimiter'],strict=True)
    header = [s.strip() for s in next(rows,[])]
    if len(header)<2 or len(header)!=len(set(header)) or not all(header):
        return {'reject':'header'}
    data, notes = [], []
    for row in rows:
        if not row:
            continue
        if len(row)==1 and row[0].lower().startswith(('note:', 'footnote:', '*')):
            notes.append(row[0])
        elif len(row)!=len(header) or notes:
            return {'reject':'columns'}
        else:
            data.append(dict(zip(header,row)))
    if not data:
        return {'reject':'empty'}
    return {'rows':data, 'footnotes':notes}


def diff(x):
    left,right = x['before'],x['after']
    if not isinstance(left,str) or not isinstance(right,str):
        raise TypeError()
    if max(len(left),len(right))>50000 or max(left.count('\n'),right.count('\n'))>2000:
        return {'reject':'size'}
    return list(difflib.unified_diff(left.splitlines(),right.splitlines(),
                                     fromfile='before',tofile='after',lineterm=''))


def extra(op,x,run,parse):
    try:
        if op=='xml_to_json':
            if not isinstance(x,str):
                raise TypeError()
            return xml_node(ElementTree.fromstring(x,forbid_dtd=True,forbid_entities=True,forbid_external=True))
        if op=='markdown_to_html':
            if not isinstance(x,str) or len(x)>50000:
                return {'reject':'invalid_markdown'}
            md = MarkdownIt('commonmark',{'html':False,'maxNesting':20}).enable('table')
            md.disable(['link','image','autolink','reference'])
            return md.render(x)
        if op=='text_clean':
            return clean(x)
        if op=='datetime_convert':
            return convert_time(x)
        if op=='unit_convert':
            return convert_unit(x)
        if op=='address_normalize':
            if not isinstance(x,dict) or not clean(x['street']):
                raise ValueError()
            out={k:clean(v) for k,v in x.items()}
            out['street']=re.sub(r'(?i)\b(street|avenue|road|boulevard)\.?$',
                                 lambda m:{'street':'St','avenue':'Ave','road':'Rd','boulevard':'Blvd'}[m[1].lower()],out['street'])
            if 'unit' in out:
                out['unit']=re.sub(r'(?i)^(apartment|apt)\.?\s+', 'Apt ',out['unit'])
            return out
        if op=='phone_normalize':
            number=phonenumbers.parse(x['number'],x['region'])
            if number.extension or not phonenumbers.is_valid_number(number):
                raise ValueError()
            return phonenumbers.format_number(number,phonenumbers.PhoneNumberFormat.E164)
        if op=='url_normalize':
            return url(x)
        if op=='file_convert':
            src,dst=x['from'],x['to']
            if not isinstance(x['text'],str):
                raise TypeError()
            if (src,dst)==('csv','json'):
                return run('csv_to_json',x['text'])
            if (src,dst)==('json','csv'):
                return run('json_to_csv',parse(x['text']))
            return {'reject':'format'}
        if op=='text_diff':
            return diff(x)
        if op=='content_deduplicate':
            if not isinstance(x,list):
                raise TypeError()
            return run('record_deduplicate',[clean(s) for s in x])
        if op=='table_extract':
            return tables(x)
    except (ValueError,TypeError,KeyError,InvalidOperation,OverflowError,ParseError,
            DefusedXmlException,ZoneInfoNotFoundError,phonenumbers.NumberParseException,csv.Error):
        return {'reject':'invalid_input'}
    raise ValueError('unsupported operation')
