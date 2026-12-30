"""Run python -m sdk.example from the repository root."""
import json
from sdk import search, describe, document_review

print(json.dumps(dict(matches=search('invoice'),description=describe('document_extract'),
                      terms=document_review())))
