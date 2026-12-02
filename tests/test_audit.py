import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from uscc_validation_claim_audit.audit import audit, claims, evidence, prose
from uscc_validation_claim_audit.phrases import USCCVALIDATION, NOUSCCVALIDATION, GENERIC_NAMES, README_PROSE_BAN
ROOT = Path(__file__).resolve().parents[1]

class AuditTests(unittest.TestCase):
    def test_lists(self):
        for items, count in ((USCCVALIDATION,50),(NOUSCCVALIDATION,24),(GENERIC_NAMES,24)):
            self.assertEqual(len(items),count); self.assertEqual(len(set(items)),count)
        self.assertFalse(set(USCCVALIDATION)&set(NOUSCCVALIDATION))
        self.assertEqual(set(README_PROSE_BAN),set(USCCVALIDATION+NOUSCCVALIDATION))
        self.assertTrue(all(any(y in n for y in USCCVALIDATION) for n in NOUSCCVALIDATION))
        self.assertTrue(all(n.replace('_',' ') in USCCVALIDATION for n in GENERIC_NAMES))

    def test_claims(self):
        for value in USCCVALIDATION:
            with self.subTest(value=value): self.assertTrue(claims(value)[0])
        for value in NOUSCCVALIDATION:
            with self.subTest(value=value): self.assertEqual(claims(value),(False,True))
        self.assertEqual(claims(prose('```\nvalidate uscc\n```')),(False,False))
        self.assertEqual(claims(prose('`validate uscc`')),(True,False))
        for value, expected in [('documented uscc validation claim false',(True,False)),('uscc validation claim audit',(True,False)),('documented no uscc validation claim false',(False,True))]: self.assertEqual(claims(value),expected)

    def test_stdnum(self):
        for source in (
            'from stdnum.cn.uscc import validate\nvalidate(x)',
            'from stdnum.cn.uscc import validate as v\nv(x)',
            'from stdnum.cn.uscc import is_valid\nis_valid(x)',
            'from stdnum.cn.uscc import is_valid as iv\niv(x)',
            'import stdnum.cn.uscc as uc\nuc.validate(x)',
            'import stdnum.cn.uscc as uc\nuc.is_valid(x)',
            'import stdnum.cn.uscc\nstdnum.cn.uscc.validate(x)',
            'import stdnum.cn.uscc\nstdnum.cn.uscc.is_valid(x)',
            'from stdnum.cn import uscc\nuscc.validate(x)',
            'from stdnum.cn import uscc\nuscc.is_valid(x)',
            'import stdnum.cn\nstdnum.cn.uscc.validate(x)',
            'import stdnum.cn\nstdnum.cn.uscc.is_valid(x)',
            'import stdnum.cn as cn\ncn.uscc.validate(x)',
            'import stdnum.cn as cn\ncn.uscc.is_valid(x)',
            'import stdnum\nstdnum.cn.uscc.validate(x)',
            'import stdnum\nstdnum.cn.uscc.is_valid(x)',
            'from stdnum.cn import vat\nvat.validate(x)',
            'from stdnum.cn import vat\nvat.is_valid(x)',
            'import stdnum.cn as cn\ncn.vat.validate(x)',
            'import stdnum.cn as cn\ncn.vat.is_valid(x)',
            'import stdnum.cn\nstdnum.cn.vat.validate(x)',
            'import stdnum.cn\nstdnum.cn.vat.is_valid(x)',
            'from stdnum.cn.uscc import validate\nx = validate(x)',
            'from stdnum.cn import uscc\nresult = uscc.is_valid(x)',
            'from module import validate_uscc\nvalidate_uscc(v)',
            'from module import validate_uscc as v\nv(x)',
            'obj.validate_uscc(x)',
            'x = thing()\nx.validate_uscc(v)',
        ):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for method in ('validate','is_valid'):
            for source in ('from stdnum.cn.uscc import '+method+' as v\nv(x)','import stdnum.cn.uscc as uc\nuc.'+method+'(x)','import stdnum.cn.uscc\nstdnum.cn.uscc.'+method+'(x)','from stdnum.cn import uscc\nuscc.'+method+'(x)','import stdnum.cn as cn\ncn.uscc.'+method+'(x)','import stdnum\nstdnum.cn.uscc.'+method+'(x)','from stdnum.cn import vat\nvat.'+method+'(x)','import stdnum.cn as cn\ncn.vat.'+method+'(x)'):
                with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)','x.validate(x)','stdnum.cn.vat.validate(x)','import stdnum.cn.vat\nstdnum.cn.vat.validate(x)','from stdnum.cn import uscc\nuscc=1\nuscc.validate(x)','from stdnum.cn.uscc import validate\ndef validate(x): pass\nvalidate(x)','import stdnum\nstdnum.uscc.validate(x)'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        try:
            from stdnum.cn import uscc, vat
            from stdnum.exceptions import InvalidChecksum, InvalidLength, InvalidFormat, ValidationError
        except ImportError: return
        for value in ('91350100M000100Y43','91110000600037341L','91350100M000100Y4-3','9135 0100 M000100Y43','000000000000000000','91350100m000100y43'): self.assertIs(uscc.is_valid(value),True)
        for value in ('91350100M000100Y44','91350100M000100Y4X','111111111111111111','91350100M000100Y4','91350100M000100Y431','',None,123,b'91350100M000100Y43'): self.assertIs(uscc.is_valid(value),False)
        for value, expected in [('91350100M000100Y43','91350100M000100Y43'),('91110000600037341L','91110000600037341L'),('91350100m000100y43','91350100M000100Y43'),('91350100M000100Y4-3','91350100M000100Y43'),(' 91350100M000100Y43','91350100M000100Y43'),('91350100M000100Y43 ','91350100M000100Y43'),('01350100M000100Y4C','01350100M000100Y4C'),('90350100M000100Y46','90350100M000100Y46'),('000000000000000000','000000000000000000')]: self.assertEqual(uscc.validate(value),expected)
        for exc, vals in [(InvalidChecksum,('91350100M000100Y44','91350100M000100Y4X','91110108MA00K2B67Q','01350100M000100Y43','90350100M000100Y43')),(InvalidLength,('91350100M000100Y4','91350100M000100Y431','','91350100M000100Y4.3','91350100M000100Y4:3','91350100M000100Y4_3','91350100M000100Y4/3','91350100M000100Y4=3','91350100M000100Y4\t3')),(InvalidFormat,('A1110000600037341L','9135010AM000100Y43','9A350100M000100Y43','91350100M000100Y4i','91350100M000100Y4S','91350100M000100Y4V','91350100M000100Y4Z','91350100M000100Y4O'))]:
            for value in vals:
                with self.subTest(value=value), self.assertRaises(exc): uscc.validate(value)
        self.assertTrue(hasattr(uscc,'calc_check_digit')); self.assertFalse(hasattr(uscc,'calc_check_digits'))
        for value, expected in [('91350100M000100Y4','3'),('91110108MA00K2B67','6'),('12345678901234567','8'),('91350100M000100Y','N'),('','0'),('91350100M000100Y43','3')]: self.assertEqual(uscc.calc_check_digit(value),expected)
        with self.assertRaises(ValueError) as caught: uscc.calc_check_digit('91350100M000100I4')
        self.assertNotIsInstance(caught.exception,ValidationError)
        for value, expected in [('91350100M000100Y4-3','91350100M000100Y43'),('9 1 110000 600037341L','91110000600037341L'),('91350100M000100Y4.3','91350100M000100Y4.3'),('','')]: self.assertEqual(uscc.compact(value),expected)
        for value, expected in [('9 1 110000 600037341L','91110000600037341L'),('91350100M000100Y44','91350100M000100Y44'),('','')]: self.assertEqual(uscc.format(value),expected)
        self.assertIs(vat,uscc); self.assertEqual(vat.validate('91350100M000100Y43'),'91350100M000100Y43'); self.assertIs(vat.is_valid('91110000600037341L'),True)
        from stdnum.exceptions import InvalidComponent
        for value, expected in [('91350100M000100Y4--3', '91350100M000100Y43'), ('91350100M000100Y43\n', '91350100M000100Y43'), ('91350100M000100Y4\u00a03', '91350100M000100Y43'), ('91350100M000100Y4\u20033', '91350100M000100Y43'), ('91350100M000100Y4\u20133', '91350100M000100Y43'), ('91350100M000100Y4\u20143', '91350100M000100Y43'), ('\uff19\uff11\uff13\uff15\uff10\uff11\uff10\uff10M000100Y43', '91350100M000100Y43'), ('9135 0100 M000100Y43', '91350100M000100Y43'), ('97350100M000100Y4G', '97350100M000100Y4G')]:
            self.assertEqual(uscc.validate(value), expected)
        for exc, vals in [(InvalidLength, ('12345', '91350100M000100Y4\u200b3', '91350100M000100Y4\x003')), (InvalidFormat, ('91350100I000100Y43',))]:
            for value in vals:
                with self.subTest(value=value), self.assertRaises(exc): uscc.validate(value)
        for value in (None, 123, b'91350100M000100Y43', 0, 1.5, True):
            with self.subTest(value=value), self.assertRaises(InvalidFormat): uscc.validate(value)
        with self.assertRaises(InvalidLength): uscc.validate({'a': 1})
        self.assertEqual(uscc.validate(['91350100M000100Y43']), '91350100M000100Y43')
        self.assertEqual(uscc.validate(('91350100M000100Y43',)), '91350100M000100Y43')
        for value in (0, 1.5, {'a': 1}, ['91350100M000100Y43', 'X']):
            self.assertIs(uscc.is_valid(value), False)
        self.assertIs(uscc.is_valid(['91350100M000100Y43']), True)
        self.assertIs(uscc.is_valid(('91350100M000100Y43',)), True)
        for value, expected in [('01350100M000100Y4', 'C'), ('90350100M000100Y4', '6'), ('97350100M000100Y4', 'G')]:
            self.assertEqual(uscc.calc_check_digit(value), expected)
        for value in ('91350100M000100S4', '91350100M000100V4', '91350100M000100Z4', '91350100M000100O4'):
            with self.subTest(value=value):
                with self.assertRaises(ValueError) as caught: uscc.calc_check_digit(value)
                self.assertNotIsInstance(caught.exception, ValidationError)
        for value, expected in [('91350100M000100Y4--3', '91350100M000100Y43'), (' 91350100M000100Y43 ', '91350100M000100Y43'), ('91350100m000100y43', '91350100M000100Y43'), ('91350100M000100Y4=3', '91350100M000100Y4=3'), ('91350100M000100Y4/3', '91350100M000100Y4/3'), ('91350100M000100Y4_3', '91350100M000100Y4_3'), ('91350100M000100Y4:3', '91350100M000100Y4:3')]:
            self.assertEqual(uscc.compact(value), expected)
        for value, expected in [('91350100m000100y43', '91350100M000100Y43'), ('91350100M000100Y4I', '91350100M000100Y4I')]:
            self.assertEqual(uscc.format(value), expected)
        self.assertTrue(issubclass(InvalidComponent, ValidationError))
        self.assertTrue(issubclass(InvalidLength, InvalidFormat))


    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.'+name+'(x)')); self.assertTrue(evidence('from module import '+name+' as v\nv(x)')); self.assertFalse(evidence(name+'(x)'))
        for module, attr in [('validators','uscc'),('idutils','is_uscc')]:
            try: lib=__import__(module)
            except ImportError: continue
            self.assertFalse(hasattr(lib,attr))
        try:
            import idutils
        except ImportError:
            return
        names = ['is_ads', 'is_arrayexpress_array', 'is_arrayexpress_experiment', 'is_ark', 'is_arxiv', 'is_arxiv_post_2007', 'is_arxiv_pre_2007', 'is_ascl', 'is_bioproject', 'is_biosample', 'is_cstr', 'is_doi', 'is_ean', 'is_ean13', 'is_ean8', 'is_email', 'is_ensembl', 'is_gnd', 'is_genome', 'is_geo', 'is_hal', 'is_handle', 'is_isbn', 'is_isbn10', 'is_isbn13', 'is_isni', 'is_issn', 'is_istc', 'is_lsid', 'is_openalex', 'is_orcid', 'is_pmcid', 'is_pmid', 'is_purl', 'is_raid', 'is_refseq', 'is_rfc3987_ipath_absolute', 'is_rfc3987_iri', 'is_ror', 'is_rrid', 'is_sha1', 'is_sra', 'is_swh', 'is_uniprot', 'is_url', 'is_urn', 'is_viaf', 'is_wikidata']
        self.assertEqual(len(names), 48)
        none_names = ['is_ads', 'is_arrayexpress_array', 'is_arrayexpress_experiment', 'is_arxiv', 'is_arxiv_post_2007', 'is_arxiv_pre_2007', 'is_ascl', 'is_bioproject', 'is_biosample', 'is_cstr', 'is_doi', 'is_email', 'is_ensembl', 'is_genome', 'is_geo', 'is_gnd', 'is_hal', 'is_handle', 'is_openalex', 'is_pmcid', 'is_pmid', 'is_raid', 'is_refseq', 'is_ror', 'is_rrid', 'is_sha1', 'is_sra', 'is_uniprot', 'is_wikidata']
        false_names = ['is_ark', 'is_ean', 'is_ean13', 'is_ean8', 'is_isbn', 'is_isbn10', 'is_isbn13', 'is_isni', 'is_issn', 'is_istc', 'is_lsid', 'is_orcid', 'is_purl', 'is_rfc3987_ipath_absolute', 'is_rfc3987_iri', 'is_swh', 'is_url', 'is_urn', 'is_viaf']
        for value in ('91350100M000100Y43', '91110000600037341L', '91350100M000100Y44'):
            with self.subTest(value=value):
                got_none = set(); got_false = set(); got_match = set()
                for name in names:
                    result = getattr(idutils, name)(value)
                    if result is None: got_none.add(name)
                    elif result is False: got_false.add(name)
                    else: got_match.add(name)
                self.assertEqual(got_none, set(none_names))
                self.assertEqual(got_false, set(false_names))
                self.assertEqual(got_match, set())
                self.assertEqual(idutils.detect_identifier_schemes(value), [])
        with self.subTest(value='000000000000000000'):
            got_none = set(); got_false = set(); got_match = set()
            for name in names:
                result = getattr(idutils, name)('000000000000000000')
                if result is None: got_none.add(name)
                elif result is False: got_false.add(name)
                else: got_match.add(name)
            self.assertEqual(got_none, set(none_names) - {'is_pmid'})
            self.assertEqual(got_false, set(false_names))
            self.assertEqual(got_match, {'is_pmid'})
            self.assertEqual(idutils.detect_identifier_schemes('000000000000000000'), ['pmid'])
        self.assertEqual(idutils.normalize_pid('91350100M000100Y43', 'uscc'), '91350100M000100Y43')
        self.assertEqual(idutils.to_url('91350100M000100Y43', 'uscc'), '')


    def test_not_evidence(self):
        for module,names in [('stdnum.cn.uscc',['compact','clean','format','calc_check_digit']),('stdnum.cn.vat',['compact','format','calc_check_digit']),('stdnum.au.acn',['validate','is_valid','calc_check_digit']),('stdnum.au.abn',['validate','is_valid','calc_check_digits']),('stdnum.au.tfn',['validate','is_valid']),('stdnum.cl.rut',['validate','is_valid','calc_check_digit']),('stdnum.luhn',['validate','is_valid']),('stdnum.isin',['validate','is_valid','from_natid']),('validators',['isin','uscc']),('idutils',['is_pmid','is_viaf','is_gnd','is_ror','is_handle','is_rfc3987_iri','is_email','is_url','is_urn','is_lsid']),('stdnum.pl.pesel',['validate']),('stdnum.fr.siren',['validate']),('stdnum.nl.bsn',['validate']),('stdnum.es.dni',['validate']),('stdnum.isni',['validate']),('stdnum.cn.ric',['validate']),('re',['match'])]:
            for name in names:
                with self.subTest(module=module,name=name): self.assertFalse(evidence('import '+module+' as m\nm.'+name+'(x)'))
        for source in ('# validate uscc\nx = "validate_uscc(x)"','import subprocess\nsubprocess.run(["checker"])','if : broken','x.is_valid(x)'): self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'a.py').write_text('from stdnum.cn import uscc'); (p/'b.py').write_text('uscc.validate(x)'); self.assertFalse(audit(p)['production_evidence'])
        for source in (
            'validate(x)',
            'is_valid(x)',
            'x.validate(x)',
            'obj.is_valid(x)',
            'import stdnum\nstdnum.uscc.validate(x)',
            'import stdnum.uscc\nstdnum.uscc.validate(x)',
            'from stdnum import uscc\nuscc.validate(x)',
            'uscc.validate(x)',
            'import stdnum.cn.vat\nstdnum.cn.vat.validate(x)',
            'stdnum.cn.vat.validate(x)',
            'import stdnum\nstdnum.cn.vat.validate(x)',
            'import stdnum.cn.uscc\nstdnum.cn.vat.validate(x)',
            'import stdnum.cn\ncn.uscc.validate(x)',
            'import stdnum.cn\ncn.vat.validate(x)',
            'from stdnum.cn.uscc import validate\ndef validate(x): pass\nvalidate(x)',
            'from stdnum.cn.uscc import validate\nclass validate: pass\nvalidate(x)',
            'from stdnum.cn.uscc import validate\nvalidate = x\nvalidate(v)',
            'from stdnum.cn.uscc import validate\nvalidate: str = x\nvalidate(v)',
            'from stdnum.cn.uscc import validate\nwith x as validate: pass\nvalidate(v)',
            'from stdnum.cn.uscc import validate\nasync with x as validate: pass\nvalidate(v)',
            'from stdnum.cn import uscc\nuscc = 2\nuscc.validate(x)',
            'from stdnum.cn import uscc\ndef uscc(): pass\nuscc.validate(x)',
            'from stdnum.cn import uscc\nwith x as uscc: pass\nuscc.validate(x)',
            'from stdnum.cn import uscc\nasync with x as uscc: pass\nuscc.validate(x)',
            'from stdnum.cn import vat\nvat = 2\nvat.validate(x)',
            'from stdnum.cn.uscc import *\nvalidate(x)',
            'from stdnum.cn.uscc import validate',
            'import stdnum.cn.uscc',
            'from stdnum.cn.uscc import validate\nvalidate',
            'from stdnum.au.acn import validate\nvalidate(x)',
            'from stdnum.au.abn import validate\nvalidate(x)',
            'from stdnum.au.tfn import validate\nvalidate(x)',
            'from stdnum.cl.rut import validate\nvalidate(x)',
            'from module import validate_uscc\ndef validate_uscc(x): pass\nvalidate_uscc(x)',
            '"validate uscc"',
            '# validate uscc\nx = "validate_uscc(x)"',
            'if : broken',
            'import subprocess\nsubprocess.run(["checker"])',
            'import re\nre.match(x, y)',
            'import re\nre.search(x, y)',
            'import re\nre.fullmatch(x, y)',
            'len(x) == 18',
            'x.isdigit()',
            'lookup(x)',
            'generate(x)',
        ):
            with self.subTest(source=source): self.assertFalse(evidence(source))


    def test_cli(self):
        def cli(*args): return subprocess.run([sys.executable,'-m','uscc_validation_claim_audit',*args],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(cli('--version').stdout.strip(),'0.1.0'); self.assertEqual(cli('audit',str(ROOT)).returncode,0); self.assertEqual(cli('audit','/nonexistent-r337').returncode,1)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'docs').mkdir(); doc=p/'docs'/'x.md'; doc.write_text('validate uscc')
            result=cli('audit',tmp,'--json'); self.assertEqual(result.returncode,2); self.assertEqual(json.loads(result.stdout)['findings'][0]['id'],'documented-uscc-validation-claim-false')
            self.assertEqual(cli('audit',tmp,'--ignore','docs','--ignore','other').returncode,0)
            verbose = cli('audit', tmp, '--ignore', 'docs', '--verbose')
            self.assertEqual(verbose.returncode, 0)
            self.assertIn('Documents:', verbose.stdout)
            doc.write_text('no uscc validation'); (p/'app.py').write_text('from stdnum.cn import uscc\nuscc.validate(x)')
            result=cli('audit',tmp,'--json'); self.assertEqual(result.returncode,2); self.assertEqual(json.loads(result.stdout)['findings'][0]['id'],'documented-no-uscc-validation-claim-false'); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'],'HIGH')
            (p/'app.py').unlink(); (p/'test_app.py').write_text('from stdnum.cn import uscc\nuscc.validate(x)'); doc.write_text('validate uscc')
            result=cli('audit',tmp,'--json'); self.assertEqual(result.returncode,0); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'],'MEDIUM'); self.assertEqual(cli('audit',tmp,'--fail-on','medium').returncode,2)
            (p/'tests').mkdir(exist_ok=True); (p/'tests'/'app.py').write_text('from stdnum.cn import uscc\nuscc.validate(x)')
            result=cli('audit',tmp,'--json'); self.assertEqual(result.returncode,0); self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'],'MEDIUM')
        text=(ROOT/'README.md').read_text(); plain=prose(text); self.assertEqual(claims(plain),(False,False))
        for value in ('uscc-validation-claim-audit','documented-uscc-validation-claim-false','documented-no-uscc-validation-claim-false'): self.assertIn(value,text); self.assertNotIn(value,plain)
        self.assertNotIn('the phrase',text.lower()); self.assertNotIn('a tool that',text.lower())
