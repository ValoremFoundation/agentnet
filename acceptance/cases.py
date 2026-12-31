"""Synthetic test inputs and expected projections, never production requests."""
from base64 import b64encode


def sample_pdf():
    """One selectable line in a minimal one-page PDF with real xref offsets."""
    stream = b'BT /F1 12 Tf 24 120 Td (Invoice AN-0001) Tj ET\n'
    objects = [
        b'<< /Type /Catalog /Pages 2 0 R >>',
        b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 240 180] '
        b'/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>',
        b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
        b'<< /Length %d >>\nstream\n' % len(stream) + stream + b'endstream',
    ]
    data = b'%PDF-1.4\n'
    offsets = []
    for i, obj in enumerate(objects, 1):
        offsets.append(len(data))
        data += b'%d 0 obj\n' % i + obj + b'\nendobj\n'
    start = len(data)
    data += b'xref\n0 6\n0000000000 65535 f \n'
    for offset in offsets:
        data += b'%010d 00000 n \n' % offset
    return data + b'trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n' % start


invoice = 'Invoice: AN-0001\nIssuer: AgentNet Test Supplier\nDate: 2026-12-30\nTotal: 1250.00\nCurrency: USD'
fields = dict(reference='AN-0001', issuer='AgentNet Test Supplier', date='2026-12-30',
              total='1250.00', currency='USD')


def padded(chars, wide=0):
    prefix = invoice + '\nNote: '
    return prefix + '界' * wide + 'a' * (chars - wide - len(prefix))


# Proposed overlap profile for preflight. No production limit is configured here.
CASES = {
    'document_extract': [
        ('invoice', invoice, fields),
        ('subtotal', invoice.replace('Total:', 'Subtotal: 1200.00\nTax: 50.00\nTotal:'), fields),
        ('unknown', invoice.split('\nTotal')[0], dict(fields, total=None, currency=None)),
        ('ambiguous', invoice + '\nTotal: 1500.00', dict(fields, total=None)),
        ('char-limit', padded(20000), fields),
        ('char-over', padded(20001), {'reject': 'size'}),
        ('byte-limit', padded(16000, 8384), fields),
        ('byte-over', padded(16001, 8384), {'reject': 'size'}),
    ],
    'json_validate': [('valid', '{"n":0}', True), ('invalid', '{"n":0', False)],
    'json_repair': [('trailing', '{"a":"A,}",}', {'a': 'A,}'}),
                    ('ambiguous', '{"a":}', {'reject': 'ambiguous'})],
    'csv_to_json': [('quotes', 'id,name\r\n007,"A, B"\r\n', [{'id': '007', 'name': 'A, B'}]),
                    ('columns', 'id,id\n1,2', {'reject': 'duplicate_header'})],
    'json_to_csv': [('quotes', [{'id': '007', 'name': 'A, B'}], 'id,name\n007,"A, B"\n'),
                    ('mixed', [{'a': 1}, None], {'reject': 'invalid_row'})],
    'html_to_markdown': [('heading', '<h1>Invoice</h1><p>Paid</p>', '# Invoice\n\nPaid'),
                         ('noise', '<nav>Home</nav><h2>Cost</h2><script>bad()</script>', '## Cost')],
    'data_normalize': [('currency', {'currency': ' usd '}, {'currency': 'USD'}),
                       ('missing', {'currency': None}, {'currency': None})],
    'record_deduplicate': [('repeat', ['A', 'B', 'A'], [2]), ('distinct', ['01', '1'], [])],
    'field_extract': [('ref', 'Reference: XY-92', 'XY-92'), ('missing', 'Total: 42', None)],
    'table_normalize': [('columns', [{'Qty': 2}, {'quantity': 0}], [{'quantity': 2}, {'quantity': 0}]),
                        ('collision', [{'Qty': 1, 'quantity': 2}], {'reject': 'conflict'})],
    'document_redact': [('mask', 'Customer ID: C-808', 'Customer ID: [REDACTED]'),
                        ('keep', 'Item ID: C-808', 'Item ID: C-808')],
    'pdf_text_extract': [('page', b64encode(sample_pdf()).decode(), 'Invoice AN-0001'),
                         ('invalid', 'bm90IGEgcGRm', {'reject': 'invalid_pdf'})],
    'json_schema_generate': [('shared', [{'x': 0}, {'x': 1, 'y': 2}, {'x': 2}], ['x']),
                             ('optional', [{'x': 0}, {'y': 2}], [])],
    'data_quality_score': [('missing', [{'total': 0}, {}, {'total': None}], 2),
                           ('present', [{'total': '0.00'}], 0)],
    'email_syntax_validate': [('tag', 'qa+test@example.org', True), ('domain', 'qa@', False)],
}
