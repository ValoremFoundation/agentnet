import unittest
from utilities import run


class More(unittest.TestCase):
    def test_xml(self):
        self.assertEqual([i['text'] for i in run('xml_to_json','<r><i>1</i><i>2</i></r>')['children']],['1','2'])
        self.assertIn('reject',run('xml_to_json','<!DOCTYPE r><r/>'))
        self.assertIn('reject',run('xml_to_json','<r>'))

    def test_markdown(self):
        self.assertIn('<table>',run('markdown_to_html','|A|B|\n|---|---|\n|1|2|'))
        for text in ['<script>bad()</script>','[bad](javascript:void)','![img](https://example.org)']:
            self.assertNotRegex(run('markdown_to_html',text),'<(script|img|a )')

    def test_clean(self):
        self.assertEqual(run('text_clean',' A\n  B\tC '),'A B C')
        self.assertIn('reject',run('text_clean',0))

    def test_time(self):
        def convert(local):
            return run('datetime_convert',{'local':local,'from':'America/New_York','to':'UTC'})
        self.assertEqual(convert('2026-12-30T09:00'),'2026-12-30T14:00:00+00:00')
        self.assertEqual(convert('2026-11-01T01:30'),{'reject':'ambiguous'})
        self.assertEqual(convert('2026-03-08T02:30'),{'reject':'nonexistent'})

    def test_unit(self):
        self.assertEqual(run('unit_convert',{'from':'in','to':'mm','value':'2.5'}),'63.5')
        self.assertIn('reject',run('unit_convert',{'from':'in','to':'kg','value':1}))

    def test_address(self):
        self.assertEqual(run('address_normalize',{'street':' 5 Test Road ','unit':'Apartment 2'}),
                         {'street':'5 Test Rd','unit':'Apt 2'})
        self.assertIn('reject',run('address_normalize',{}))

    def test_phone(self):
        self.assertEqual(run('phone_normalize',dict(number='(202) 555-0123',region='US')),'+12025550123')
        self.assertIn('reject',run('phone_normalize',dict(number='00',region='US')))

    def test_url(self):
        self.assertEqual(run('url_normalize','HTTPS://EXAMPLE.ORG:443/a?b=2#x'),'https://example.org/a?b=2')
        for u in ['file:///a','https://me@example.org','javascript:alert(1)']:
            self.assertIn('reject',run('url_normalize',u))

    def test_file(self):
        self.assertEqual(run('file_convert',{'from':'csv','to':'json','text':'a\n1'}),[{'a':'1'}])
        self.assertEqual(run('file_convert',{'from':'json','to':'csv','text':'[{"a":"1"}]'}),'a\n1\n')
        self.assertIn('reject',run('file_convert',{'from':'pdf','to':'xls','text':'xx'}))

    def test_diff(self):
        self.assertEqual(run('text_diff',dict(before='old',after='new'))[-2:],['-old','+new'])
        self.assertIn('reject',run('text_diff',dict(before='x'*50001,after='new')))

    def test_duplicates(self):
        self.assertEqual(run('content_deduplicate',['a  b','a b','a B']),[1])
        self.assertIn('reject',run('content_deduplicate',[0]))

    def test_table(self):
        self.assertEqual(run('table_extract',dict(text='A,B\n1,2\nNote: x',delimiter=',')),
                         {'rows':[{'A':'1','B':'2'}],'footnotes':['Note: x']})
        self.assertIn('reject',run('table_extract',dict(text='A,B\n1',delimiter=',')))


if __name__ == "__main__":
    unittest.main()
