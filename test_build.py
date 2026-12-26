"""Run on the build host. No sample script is executed in KeyShot."""
import io,json,zipfile,tempfile,unittest,sys,subprocess
from pathlib import Path
from build import generate,collect,NAME,ROOT,SOURCE

class Packages(unittest.TestCase):
    def test_single_canonical_skill(self):
        matches = []
        for entry in (ROOT / 'ai/skills').rglob('SKILL.md'):
            metadata = entry.read_text(encoding='utf-8').split('---',2)[1]
            for line in metadata.splitlines():
                if line.startswith('name:') and line.split(':',1)[1].strip(" \"'") == NAME:
                    matches.append(entry)
        self.assertEqual(matches, [SOURCE / 'SKILL.md'])

    def test_flat_reference(self):
        public = ROOT / 'lux python material scripting guide and parameters/Material Flat.txt'
        bundled = SOURCE / 'references/repo/AI/materials/Material_Flat.txt'
        clean = public.read_text(encoding='utf-8').rstrip('\n')
        self.assertNotIn('\u200b', clean)
        self.assertEqual(clean, bundled.read_text(encoding='utf-8').rstrip('\n'))

    def test_distributions(self):
        outputs=generate()
        self.assertEqual(outputs,generate())
        outputs.pop('SHA256SUMS')
        self.assertEqual(len(outputs),3)
        source,pkg=collect()
        for filename,raw in outputs.items():
            with self.subTest(package=filename),zipfile.ZipFile(io.BytesIO(raw)) as z,tempfile.TemporaryDirectory() as td:
                prefix=('' if filename.endswith('-skill.zip') else 'skills/')+NAME+'/'
                self.assertEqual({p[len(prefix):]:z.read(p) for p in z.namelist() if p.startswith(prefix)},source)
                self.assertEqual(sum(p.endswith('/SKILL.md') for p in z.namelist()),1)
                for path in z.namelist():
                    if path.endswith('plugin.json'):
                        m=json.loads(z.read(path))
                        self.assertEqual((m['name'],m['version']),(NAME,pkg['version']))
                z.extractall(td)
                checker=Path(td)/prefix/'scripts/verify_symbols.py'
                sample=Path(td)/'case.py'
                index = Path(td)/prefix/'references/api/2026.3/symbols.json'
                sample.write_text('import lux\nprint(lux.getCameras())\n', encoding='utf8')
                report = subprocess.check_output(
                    [sys.executable, str(checker), str(sample), '--index', str(index), '--json'],
                    text=True,
                )
                evidence = json.loads(report)['index']
                self.assertEqual(Path(evidence['path']), index)
                self.assertEqual(evidence['build'], '2026.3')
                pin = next(row['sha256'] for row in pkg['bundled_tools']
                           if row['path'] == 'references/api/2026.3/symbols.json')
                self.assertEqual(evidence['sha256'], pin)
                cases=[
                    ('lux.getSceneMaterials()',0),('lux.getModelSets()',0),
                    ('lux.getImageStyles()',0),('lux.getMultiMaterial(name="Steel")',0),
                    ('lux.getColorways()',0),('lux.getCameras()',0),
                    ('lux.getEnvironments()',0),('lux.getStudios()',0),
                    ('lux.isHeadless()',0),('lux.fakeMethod()',1),
                    ('lux.getMultiMaterial()',2),('lux.getInputDialog()',2),
                    ('luxmath.getSceneMaterials()',1)]
                for call,expected in cases:
                    with self.subTest(call=call):
                        sample.write_text('import lux, luxmath\n'+call+'\n',encoding='utf8')
                        result=subprocess.run([sys.executable,str(checker),str(sample),'--strict'],capture_output=True,text=True)
                        self.assertEqual(result.returncode,expected,result.stdout+result.stderr)
                        if call=='lux.getInputDialog()':
                            self.assertIn('S-HEADLESS-GUARD',result.stdout)
if __name__=='__main__':
    unittest.main()
