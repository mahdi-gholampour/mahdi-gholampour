import json
from dataclasses import replace
from pathlib import Path
import socket
import tempfile
import unittest
from telemetry_lab.protocol import (ProtocolError, decode_response, frame, receive, reply,
                                    read_snapshot, simulator)
from telemetry_lab.shift import DataError, Historian, Sample, analyze, scenario
from telemetry_lab.__main__ import execute


class ProtocolTests(unittest.TestCase):
    def test_fragmented_frame(self):
        a, b = socket.socketpair()
        with a, b:
            raw = frame(17, 1, bytes([4, 0, 0, 0, 9]))
            for i in range(len(raw)):
                a.sendall(raw[i:i + 1])
            self.assertEqual(receive(b), (17, 1, bytes([4, 0, 0, 0, 9])))

    def test_truncated_frame(self):
        a, b = socket.socketpair()
        with a, b:
            a.sendall(b"\x00\x01")
            a.shutdown(socket.SHUT_WR)
            with self.assertRaises(ProtocolError):
                receive(b)

    def test_wrong_response_identity_and_size(self):
        pdu = bytes([4, 18]) + bytes(18)
        for tx, unit, data in [(8, 1, pdu), (7, 2, pdu), (7, 1, pdu[:-1]), (7, 1, bytes([132, 2]))]:
            with self.subTest(tx=tx, unit=unit, data=data), self.assertRaises(ProtocolError):
                decode_response(7, tx, unit, data)

    def test_no_write_and_out_of_range(self):
        values = tuple(range(9))
        self.assertEqual(reply(bytes([6, 0, 0, 0, 1]), values), bytes([134, 1]))
        self.assertEqual(reply(bytes([4, 0, 8, 0, 2]), values), bytes([132, 2]))
        self.assertEqual(reply(bytes([4, 0, 0, 0, 0]), values), bytes([132, 3]))
        self.assertEqual(reply(bytes([4]), values), bytes([132, 3]))

    def test_actual_tcp_roundtrip(self):
        sample = list(scenario())[0]
        with simulator(sample.registers()) as device:
            self.assertEqual(Sample.from_registers(read_snapshot(device.server_address[1], 3)), sample)
            with socket.create_connection(device.server_address, timeout=2) as client:
                client.sendall(frame(9, 1, bytes([6, 0, 0, 0, 1])))
                self.assertEqual(receive(client), (9, 1, bytes([134, 1])))

    def test_32_bit_counter(self):
        sample = Sample(1, 60, 1, 70000, 68000, 620, 1)
        self.assertEqual(Sample.from_registers(sample.registers()), sample)

    def test_invalid_register(self):
        for raw in [(1,) * 8, (1,) * 8 + (True,), (1,) * 8 + (65536,)]:
            with self.assertRaises(DataError):
                Sample.from_registers(raw)


class ShiftTests(unittest.TestCase):
    def setUp(self):
        self.samples = list(scenario())

    def test_historian_replay_and_conflict(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "shift.sqlite3"
            with Historian(p) as h:
                self.assertTrue(h.ingest(self.samples[0]))
                self.assertFalse(h.ingest(self.samples[0]))
                with self.assertRaises(DataError):
                    h.ingest(replace(self.samples[0], temp_tenths=999))
                self.assertEqual(h.samples(), self.samples[:1])
            with Historian(p) as h:
                self.assertEqual(h.samples(), self.samples[:1])

    def test_known_shift_and_loss_balance(self):
        k = analyze(self.samples)["kpi"]
        self.assertEqual((k["planned_seconds"], k["run_seconds"]), (1620, 1260))
        self.assertEqual(k["total_parts"], 555)
        self.assertAlmostEqual(k["oee"], k["availability"] * k["performance"] * k["quality"])
        self.assertEqual(sum(k["loss_seconds"].values()) + k["fully_productive_seconds"], k["planned_seconds"])
        self.assertEqual(k["loss_seconds"]["Mechanical stop"], 180)
        self.assertEqual(k["loss_seconds"]["Material stop"], 180)

    def test_missing_and_duplicate(self):
        for s in [self.samples[:11] + self.samples[12:], self.samples + self.samples[:1]]:
            self.assertIsNone(analyze(s)["kpi"])
            self.assertEqual(analyze(s)["status"], "incomplete")

    def test_quality_bad(self):
        s = self.samples.copy()
        s[2] = replace(s[2], quality=0)
        self.assertIsNone(analyze(s)["kpi"])

    def test_reset(self):
        s = self.samples.copy()
        s[3] = replace(s[3], total=0, rejects=0)
        self.assertIsNone(analyze(s)["kpi"])

    def test_over_ideal_capacity(self):
        s = self.samples.copy()
        s[0] = replace(s[0], total=100)
        self.assertIsNone(analyze(s)["kpi"])

    def test_count_outside_running(self):
        s = self.samples.copy()
        s[6] = replace(s[6], total=s[6].total+1)
        self.assertIsNone(analyze(s)["kpi"])

    def test_no_planned_time(self):
        s = [replace(v, state=0, total=0, rejects=0) for v in self.samples]
        result = analyze(s)
        self.assertEqual(result["status"], "no_planned_production")
        self.assertIsNone(result["kpi"])

    def test_stopped_shift(self):
        s = [replace(v, state=2, total=0, rejects=0) for v in self.samples]
        k = analyze(s)["kpi"]
        self.assertEqual(k["oee"], 0)
        self.assertIsNone(k["performance"])
        self.assertIsNone(k["quality"])

    def test_end_to_end_and_missing_dashboard(self):
        with tempfile.TemporaryDirectory() as folder:
            complete = Path(folder) / "complete"
            result = execute(complete)
            self.assertEqual(result["tcp_transactions"], 31)
            self.assertEqual(result["duplicate_replays_ignored"], 1)
            self.assertEqual(result["status"], "complete")
            self.assertEqual(result, json.loads((complete / "shift-report.json").read_text()))
            self.assertIn("Overall equipment effectiveness", (complete / "dashboard.html").read_text())
            missing = Path(folder) / "missing"
            r = execute(missing, True)
            self.assertEqual(r["missing_intervals"], [12])
            self.assertIsNone(r["kpi"])
            self.assertIn("KPIs withheld", (missing / "dashboard.html").read_text())


if __name__ == "__main__":
    unittest.main()
