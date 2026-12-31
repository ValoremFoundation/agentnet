"""Offline candidate handlers for bounded, synthetic evaluation only."""
import csv
import io
import json
import math
import re
import subprocess
import sys
from base64 import b64decode
from html.parser import HTMLParser


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('duplicate key')
    return result


def invalid(_):
    raise ValueError('nonfinite')


def parse(text):
    return json.loads(text, object_pairs_hook=unique, parse_constant=invalid,
                      parse_float=lambda s: float(s) if math.isfinite(float(s)) else invalid(s))


def repair(text):
    # Only remove unambiguous final separators. Preserve quoted strings.
    tokens = re.compile(r'"(?:[^"\\]|\\.)*"|,(?=\s*[}\]])')
    def replace(match):
        if match[0] != ',':
            return match[0]
        preceding = text[:match.start()].rstrip()
        if not preceding or preceding[-1] in '[{,:':
            raise ValueError('missing item')
        return ''
    try:
        return parse(tokens.sub(replace, text))
    except ValueError:
        return {'reject': 'ambiguous'}


class Markdown(HTMLParser):
    """Limited to headings, paragraphs, line breaks and plain inline text."""
    hidden = {'nav', 'script', 'style', 'template', 'aside', 'noscript'}

    def __init__(self):
        super().__init__()
        self.skip = []
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in self.hidden:
            self.skip.append(tag)
        elif not self.skip:
            if re.fullmatch('h[1-6]', tag):
                self.parts.append('\n\n' + '#' * int(tag[1]) + ' ')
            elif tag in ('p', 'div'):
                self.parts.append('\n\n')
            elif tag == 'br':
                self.parts.append('\n')

    def handle_endtag(self, tag):
        if self.skip:
            if tag == self.skip[-1]:
                self.skip.pop()
        elif tag in ('p', 'div') or re.fullmatch('h[1-6]', tag):
            self.parts.append('\n\n')

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(re.sub(r'\s+', ' ', data))


def records(value):
    return isinstance(value, list) and all(isinstance(x, dict) for x in value)


def run(op, x):
    if len(json.dumps(x, ensure_ascii=False, allow_nan=False).encode()) > 1000000:
        return {'reject': 'size'}
    if op in ('json_validate','json_repair','csv_to_json','html_to_markdown','field_extract',
              'document_redact','pdf_text_extract','email_syntax_validate') and not isinstance(x,str):
        return {'reject': 'type'}
    if op == 'json_validate':
        try:
            parse(x)
            return True
        except ValueError:
            return False
    if op == 'json_repair':
        return repair(x)
    if op == 'csv_to_json':
        reader = csv.reader(io.StringIO(x.removeprefix('\ufeff'), newline=''), strict=True)
        keys = next(reader, [])
        if not keys or any(not k.strip() for k in keys):
            return {'reject':'header'}
        if len(keys) != len(set(keys)):
            return {'reject':'duplicate_header'}
        result = []
        for row in reader:
            if len(row) != len(keys):
                return {'reject':'columns'}
            result.append(dict(zip(keys, row)))
        return result
    if op in ('table_normalize','json_to_csv','data_quality_score','json_schema_generate') and not records(x):
        return {'reject':'invalid_row'}
    if op == 'json_to_csv':
        if not x or not x[0]:
            return {'reject':'empty'}
        dest = io.StringIO(newline='')
        writer = csv.writer(dest, lineterminator='\n')
        def unsafe(v):
            return isinstance(v,str) and (v.startswith(('\t','\r','\n')) or v.lstrip().startswith(('=','+','-','@')))
        if any(unsafe(k) or not k.strip() for k in x[0]):
            return {'reject':'header'}
        writer.writerow(x[0])
        for row in x:
            if row.keys() != x[0].keys() or any(isinstance(v,(list,dict)) or unsafe(v) for v in row.values()):
                return {'reject':'invalid_row'}
            writer.writerow([row[k].replace('\r\n','\n').replace('\r','\n') if isinstance(row[k],str) else row[k] for k in x[0]])
        return dest.getvalue()
    if op == 'html_to_markdown':
        parser = Markdown()
        parser.feed(x)
        parser.close()
        return re.sub(r'\n[ \n]*\n', '\n\n', ''.join(parser.parts)).strip()
    if op == 'data_normalize':
        if not isinstance(x,dict) or 'currency' not in x:
            return {'reject':'currency'}
        code = x['currency']
        if code is None:
            return x
        if not isinstance(code,str) or not re.fullmatch('[A-Za-z]{3}',code.strip()):
            return {'reject':'currency'}
        return dict(x,currency=code.strip().upper())
    if op == 'record_deduplicate':
        if not isinstance(x,list) or not all(isinstance(k,str) and k.strip() for k in x):
            return {'reject':'invalid_key'}
        seen, repeated = set(), []
        for i,k in enumerate(x):
            if k in seen:
                repeated.append(i)
            seen.add(k)
        return repeated
    if op == 'field_extract':
        refs = re.findall(r'(?im)^[ \t]*(?:reference|ref)[ \t]*:[ \t]*([^\r\n]+)', x)
        return (refs[0].strip() or None) if len(refs)==1 else None
    if op == 'table_normalize':
        result = []
        for row in x:
            item = {}
            for key, value in row.items():
                k = 'quantity' if key.strip().lower() in ('qty','quantity') else key.strip()
                if not k or k in item:
                    return {'reject':'conflict'}
                item[k] = value
            result.append(item)
        return result
    if op == 'document_redact':
        return re.sub(r'(?im)^([ \t]*customer[ \t]+id[ \t]*:[ \t]*)[^\r\n]+',r'\g<1>[REDACTED]',x)
    if op == 'pdf_text_extract':
        try:
            data = b64decode(x,validate=True)
        except ValueError:
            return {'reject':'invalid_pdf'}
        if not data.startswith(b'%PDF-'):
            return {'reject':'invalid_pdf'}
        info = subprocess.run(['pdfinfo','-'],input=data,capture_output=True,timeout=5)
        pages = re.search(rb'(?m)^Pages:\s+(\d+)',info.stdout)
        if info.returncode or not pages:
            return {'reject':'invalid_pdf'}
        if int(pages[1]) > 5:
            return {'reject':'size'}
        result = subprocess.run(['pdftotext','-f','1','-l','5','-enc','UTF-8','-','-'],
            input=data,capture_output=True,timeout=5)
        if result.returncode:
            return {'reject':'invalid_pdf'}
        text = result.stdout.decode().strip()
        return text if text else {'reject':'no_text'}
    if op == 'json_schema_generate':
        if not x:
            return {'reject':'empty'}
        common = set(x[0])
        for row in x[1:]:
            common.intersection_update(row)
        return sorted(common)
    if op == 'data_quality_score':
        return sum(row.get('total') is None for row in x)
    if op == 'email_syntax_validate':
        local, sep, domain = x.partition('@')
        return bool(sep and len(x)<=254 and len(local)<=64 and
                    re.fullmatch(r"[a-zA-Z0-9_+%.'-]+",local) and '..' not in local and
                    not local.startswith('.') and not local.endswith('.') and '.' in domain and
                    all(re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?',label)
                        for label in domain.split('.')))
    from more_utilities import extra
    return extra(op,x,run,parse)


if __name__ == '__main__':
    for line in sys.stdin:
        row = parse(line)
        try:
            projection = run(row['operation'], row['input'])
        except (OSError, subprocess.TimeoutExpired, csv.Error, UnicodeError, RecursionError, ValueError):
            projection = {'error':'processing_failed'}
        print(json.dumps({'id':row['id'],'result':projection},allow_nan=False))
