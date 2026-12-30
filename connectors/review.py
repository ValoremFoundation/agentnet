"""Local reference projection only. Never contact providers or execute a service."""
from pathlib import Path
import json

root=Path(__file__).resolve().parents[1]
rows=json.loads((root/'catalog/operations.json').read_text(encoding='utf8'))['operations']
contract=json.loads((root/'catalog/document-review.json').read_text(encoding='utf8'))

def project(name,args):
    search=name=='agentnet.discover'
    key='query' if search else 'offer'
    if name not in ('agentnet.discover','agentnet.describe') or not isinstance(args,dict) or set(args)!={key}:
        raise ValueError('Unsupported request')
    value=args[key]
    if not isinstance(value,str) or not value.strip() or len(value)>100:
        raise ValueError('Invalid identifier or query')
    found=[]
    for row in rows:
        public={k:row[k] for k in ('id','family','status')}
        terms=list(public.values())
        if row['id']=='document_extract':
            terms+=contract['aliases']
            public['fields']=contract['fields']
        if search:
            if value.strip().casefold().replace(' ','_') in '_'.join(terms).casefold().replace(' ','_'):
                found.append(public)
        elif row['id']==value:
            return public
    if search:return found[:5]
    raise ValueError('Unknown operation')
