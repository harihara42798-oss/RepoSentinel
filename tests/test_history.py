import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class TimelineTests(unittest.TestCase):
    def test_intermediate_risk_survives_repair(self):
        with tempfile.TemporaryDirectory() as folder:
            demo = Path(__file__).resolve().parents[1] / 'demo.py'
            output = subprocess.check_output([sys.executable, str(demo)], cwd=folder)
            report = json.loads(output)
            points = report['timeline']
            self.assertEqual([p['score'] for p in points], [100, 75, 100])
            self.assertEqual(points[1]['introduced'], points[2]['resolved'])
            self.assertEqual(report['introduced'], [])
            self.assertIn('Resolved · write-all', (Path(folder) / 'report.html').read_text(encoding='utf-8'))
            self.assertEqual(report, json.loads((Path(folder) / 'report.json').read_text()))

    def test_history_limit(self):
        result = subprocess.run([sys.executable, '-m', 'reposentinel', '--history', '101'],
                                capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b'between 2 and 100', result.stderr)
