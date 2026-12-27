"""Offline checks for repository contracts. Run from the repository root."""
import ast
import json
from pathlib import Path
import re
import unittest
import zipfile


class Contracts(unittest.TestCase):
    def test_python_syntax(self):
        for folder in ['src', 'monitoring']:
            for path in Path(folder).rglob('*.py'):
                ast.parse(path.read_text(encoding='utf-8'), filename=str(path))

    def test_avro_event_fields(self):
        schemas = list(Path('schemas').rglob('*.avsc'))
        self.assertEqual(len(schemas), 3)
        for path in schemas:
            record = json.loads(path.read_text(encoding='utf-8'))
            self.assertEqual(record['type'], 'record')
            fields = [field['name'] for field in record['fields']]
            self.assertIn('event_id', fields)
            self.assertEqual(len(fields), len(set(fields)))

    def test_topic_initialization(self):
        compose = Path('docker-compose.yml').read_text(encoding='utf-8')
        topics = re.search(r'for topic in (.+?); do', compose).group(1).split()
        self.assertEqual(len(topics), 9)
        self.assertEqual(len(set(topics)), 9)
        for name in ['news_raw', 'news_signals', 'market_ticks_raw',
                     'market_signals', 'dead_letter_queue', 'transactions_raw']:
            self.assertIn(name, topics)

    def test_clickhouse_tables_created_once(self):
        sql = '\n'.join(p.read_text(encoding='utf-8')
                        for p in Path('clickhouse/init').glob('*.sql'))
        names = re.findall(r'CREATE TABLE IF NOT EXISTS finstream\.(\w+)', sql)
        self.assertCountEqual(names, [
            'fraud_scores_rt', 'fraud_alerts', 'market_signals_rt',
            'silver_transactions', 'silver_market_ticks', 'silver_market_news'
        ])

    def test_powerbi_template(self):
        with zipfile.ZipFile('powerbi/FinStream.pbit') as template:
            self.assertIsNone(template.testzip())
            self.assertNotIn('DataModel', template.namelist())
            model = json.loads(template.read('DataModelSchema').decode('utf-16-le'))['model']
            names = [t['name'] for t in model['tables']
                     if t['name'].startswith(('fact_', 'dim_'))]
            self.assertEqual(len(names), 11)
            docs = Path('powerbi/README.md').read_text(encoding='utf-8')
            for name in names:
                self.assertIn('### ' + name + '\n', docs)

    def test_readme_links(self):
        for path in [Path('README.md'), Path('powerbi/README.md')]:
            for url in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
                if not url.startswith(('https://', '#')):
                    self.assertTrue((path.parent / url).exists(), url)
