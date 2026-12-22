import unittest
from osint.correlate import correlate, normalize

class TestCorrelate(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(normalize('domain', 'LAB.EXAMPLE.'), 'lab.example')
    def test_invalid(self):
        for value in ('-bad.example', 'https://example.org', '127.0.0.1'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                normalize('domain', value)
    def test_hash(self):
        self.assertEqual(normalize('sha256', 'A'*64), 'a'*64)
        with self.assertRaises(ValueError): normalize('sha256', 'xyz')
    def test_deduplication(self):
        a = dict(kind='domain', value='LAB.EXAMPLE.', source='https://a.example/report', observed='2026-01-01')
        b = dict(a, source='https://b.example/report')
        out = correlate([a, a, b])
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]['source_count'], 2)
        self.assertEqual(len(out[0]['observations']), 2)
    def test_reject_credentials(self):
        with self.assertRaises(ValueError):
            correlate([dict(kind='domain', value='lab.example', source='https://user:pass@a.example', observed='2026-01-01')])

    def test_reject_ambiguous_provenance(self):
        for source in ('https://@a.example/report', 'https://:@a.example/report',
                       'https://a.example/report?', 'https://a.example/report#',
                       'https://a.example/re\tport', 'https://a.example/re port'):
            with self.subTest(source=source), self.assertRaises(ValueError):
                correlate([dict(kind='domain', value='lab.example', source=source,
                                observed='2026-01-01')])
