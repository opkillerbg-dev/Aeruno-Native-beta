import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "spike_isolation_check.py"
SPEC = importlib.util.spec_from_file_location("spike_isolation_check", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

class SpikeIsolationTests(unittest.TestCase):
    def make_tree(self, root: Path, main_manifest: str) -> None:
        (root / "app/src/main").mkdir(parents=True)
        (root / "app/src/spike").mkdir(parents=True)
        (root / "spikewriter/src/main").mkdir(parents=True)
        (root / "app/src/main/AndroidManifest.xml").write_text(main_manifest, encoding="utf-8")
        (root / "app/src/spike/AndroidManifest.xml").write_text(
            '<uses-permission android:name="android.permission.health.READ_STEPS"/>', encoding="utf-8"
        )
        (root / "app/src/spike/Spike.kt").write_text(
            'private const val MARKER = "AERUNO_P0_5_SPIKE_DIAGNOSTICS_ONLY"', encoding="utf-8"
        )
        (root / "spikewriter/src/main/AndroidManifest.xml").write_text(
            '<uses-permission android:name="android.permission.health.WRITE_STEPS"/>', encoding="utf-8"
        )
        (root / "spikewriter/src/main/Main.kt").write_text(
            'AlertDialog(); insertRecords(listOf(record)); deleteRecords<StepsRecord>(recordIdsList = emptyList(), clientRecordIdsList = listOf("aeruno-p0-5-d09-overlap-test"))',
            encoding="utf-8",
        )

    def test_separate_manifests_are_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_tree(root, '<manifest/>')
            self.assertEqual([], MODULE.source_issues(root))

    def test_main_app_cannot_declare_health_connect_or_location_permissions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.make_tree(root, '<uses-permission android:name="android.permission.health.WRITE_STEPS"/>')
            self.assertTrue(any("forbidden main-source" in issue for issue in MODULE.source_issues(root)))

if __name__ == "__main__":
    unittest.main()
