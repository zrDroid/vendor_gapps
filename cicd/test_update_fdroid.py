import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("update_fdroid", Path(__file__).with_name("update-fdroid.py"))
updater = importlib.util.module_from_spec(spec)
spec.loader.exec_module(updater)


class MetadataTest(unittest.TestCase):
    def test_updater_rejects_stale_hash_before_network(self):
        metadata = json.loads(updater.META.read_text())
        metadata["sha256"] = "0" * 64
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fdroid-release.json"
            path.write_text(json.dumps(metadata))
            with patch.object(updater, "META", path), patch.object(updater, "get") as get, patch("sys.argv", ["update-fdroid.py"]):
                with self.assertRaisesRegex(ValueError, "sha256"):
                    updater.main()
                get.assert_not_called()
