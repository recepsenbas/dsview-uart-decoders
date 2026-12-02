import importlib.util
import pathlib
import sys
import types
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


def install_sigrokdecode_stub():
    module = types.ModuleType('sigrokdecode')
    module.Decoder = object
    module.SRD_CONF_SAMPLERATE = 10000
    module.OUTPUT_ANN = 0
    sys.modules['sigrokdecode'] = module


def load_decoder(name, relative_path):
    install_sigrokdecode_stub()
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class DualUartLinesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_decoder(
            'dual_uart_lines_pd', 'decoders/dual_uart_lines/pd.py')

    def setUp(self):
        self.decoder = self.module.Decoder()
        self.decoder.samplerate = 1_000_000
        self.decoder.out_ann = 0
        self.decoder.options = {
            'empty_lines': 'no',
            'packet_gap_ms': 10,
            'highlight_ch1': 'yes',
            'max_length': 1024,
        }
        self.output = []
        self.decoder.put = (
            lambda ss, es, output, data:
                self.output.append((ss, es, data)))

    def emit(self, channel, text, ss, es):
        self.decoder.buffers[channel] = bytearray(text.encode('ascii'))
        self.decoder.line_starts[channel] = ss
        self.decoder._emit_line(channel, es)

    def rows(self):
        return [self.output[index:index + 3]
                for index in range(0, len(self.output), 3)]

    def test_related_lines_share_packet_timestamp(self):
        self.emit(0, '+CPIN: READY', 1000, 2100)
        self.emit(0, 'OK', 2300, 2500)

        rows = self.rows()
        self.assertEqual(rows[0][0][2][1][0], '000000.000 ms')
        self.assertEqual(rows[1][0][2][1][0], '000000.000 ms')
        self.assertEqual(rows[0][2][2][1][0], '+CPIN: READY')
        self.assertEqual(rows[1][2][2][1][0], 'OK')

    def test_long_gap_starts_new_packet(self):
        self.emit(0, 'FIRST', 1000, 2000)
        self.emit(0, 'SECOND', 22000, 23000)

        rows = self.rows()
        self.assertEqual(rows[0][0][2][1][0], '000000.000 ms')
        self.assertEqual(rows[1][0][2][1][0], '000021.000 ms')

    def test_ch1_emphasis_covers_all_visible_columns(self):
        self.emit(1, '+CME ERROR: SIM not inserted', 1000, 3200)

        row = self.rows()[0]
        self.assertEqual(row[0][2][1][0], '𝟬𝟬𝟬𝟬𝟬𝟬.𝟬𝟬𝟬 𝙢𝙨')
        self.assertEqual(row[1][2][1][0], '𝘾𝙃𝟭')
        self.assertEqual(
            row[2][2][1][0],
            '+𝘾𝙈𝙀 𝙀𝙍𝙍𝙊𝙍: 𝙎𝙄𝙈 𝙣𝙤𝙩 𝙞𝙣𝙨𝙚𝙧𝙩𝙚𝙙')

    def test_ch1_emphasis_can_be_disabled(self):
        self.decoder.options['highlight_ch1'] = 'no'
        self.emit(1, 'AT+CSQ', 1000, 1800)

        row = self.rows()[0]
        self.assertEqual(row[0][2][1][0], '000000.000 ms')
        self.assertEqual(row[1][2][1][0], 'CH1')
        self.assertEqual(row[2][2][1][0], 'AT+CSQ')


class UartLineAtTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_decoder(
            'uart_line_at_pd', 'decoders/uart_line_at/pd.py')

    def setUp(self):
        self.decoder = self.module.Decoder()
        self.decoder.out_ann = 0
        self.decoder.options = {
            'empty_lines': 'no',
            'direction': 'yes',
            'max_length': 1024,
        }
        self.output = []
        self.decoder.put = (
            lambda ss, es, output, data:
                self.output.append((ss, es, data)))

    def feed(self, values, direction=0):
        for index, value in enumerate(values):
            self.decoder.decode(
                index * 10, index * 10 + 9,
                ('DATA', direction, (value, [])))

    def test_crlf_produces_one_line(self):
        self.feed(b'AT+CPIN?\r\n')

        self.assertEqual(len(self.output), 1)
        self.assertEqual(self.output[0][2][1][0], 'RX: AT+CPIN?')

    def test_final_unterminated_line_is_preserved(self):
        self.feed(b'OK', direction=1)
        self.decoder.end()

        self.assertEqual(len(self.output), 1)
        self.assertEqual(self.output[0][2][1][0], 'TX: OK')


if __name__ == '__main__':
    unittest.main()
