"""Run on the build host. No sample script is executed in KeyShot."""
import io,json,zipfile,tempfile,unittest,sys,subprocess
from pathlib import Path
from build import generate,collect,NAME

class Packages(unittest.TestCase):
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
