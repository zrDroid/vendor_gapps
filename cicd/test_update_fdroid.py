import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("update_fdroid", Path(__file__).with_name("update-fdroid.py"))
updater = importlib.util.module_from_spec(spec)
spec.loader.exec_module(updater)


class MetadataTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.apk = Path(tmp.name) / "FDroid.apk"
        self.meta = Path(tmp.name) / "fdroid-release.json"
        self.apk.write_bytes(b"test APK bytes")
        self.expected = {
            "package": updater.APP,
            "versionCode": 2000053,
            "versionName": "2.0.3",
            "sha256": hashlib.sha256(self.apk.read_bytes()).hexdigest(),
            "signerSha256": updater.SIGNER,
            "source": "https://f-droid.org/repo/org.fdroid.fdroid_2000053.apk",
        }
        self.meta.write_text(json.dumps(self.expected))
        for name, value in (("APK", self.apk), ("META", self.meta)):
            patcher = patch.object(updater, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        verifier = patch.object(updater, "verify", return_value=(2000053, "2.0.3"))
        verifier.start()
        self.addCleanup(verifier.stop)

    def test_check_is_offline_and_read_only(self):
        before = self.meta.read_bytes()
        with patch("sys.argv", ["update-fdroid.py", "--check"]), patch.object(updater, "get") as get:
            updater.main()
            get.assert_not_called()
        self.assertEqual(self.meta.read_bytes(), before)

    def test_each_metadata_field_is_validated(self):
        for key, value in self.expected.items():
            with self.subTest(field=key):
                self.meta.write_text(json.dumps({**self.expected, key: "stale"}))
                with self.assertRaisesRegex(ValueError, key):
                    updater.check_metadata()

    def test_missing_metadata_fails(self):
        self.meta.unlink()
        with self.assertRaisesRegex(ValueError, "Cannot read"):
            updater.check_metadata()

    def test_changed_apk_fails_hash_check(self):
        self.apk.write_bytes(b"different test APK bytes")
        with self.assertRaisesRegex(ValueError, "sha256"):
            updater.check_metadata()

    def test_stale_metadata_never_reaches_no_update_path(self):
        self.meta.write_text(json.dumps({**self.expected, "sha256": "0" * 64}))
        before = self.meta.read_bytes()
        with patch("sys.argv", ["update-fdroid.py"]), patch.object(updater, "get") as get:
            with self.assertRaisesRegex(ValueError, "sha256"):
                updater.main()
            get.assert_not_called()
        self.assertEqual(self.meta.read_bytes(), before)

    def test_current_or_newer_version_preserves_valid_bundle(self):
        before = self.meta.read_bytes()
        for version in (2000053, 2000052):
            with self.subTest(recommended=version):
                release = {"suggestedVersionCode": version, "packages": [{"versionCode": version}]}
                with patch("sys.argv", ["update-fdroid.py"]), patch.object(updater, "get", return_value=json.dumps(release).encode()) as get:
                    updater.main()
                    get.assert_called_once_with("https://f-droid.org/api/v1/packages/" + updater.APP)
                self.assertEqual(self.meta.read_bytes(), before)

    def test_invalid_signature_is_not_ignored(self):
        with patch.object(updater, "verify", side_effect=ValueError("Unexpected signer")):
            with self.assertRaisesRegex(ValueError, "Unexpected signer"):
                updater.check_metadata()


if __name__ == "__main__":
    unittest.main()
