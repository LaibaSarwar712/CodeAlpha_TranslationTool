import unittest
from unittest.mock import Mock, patch
from music_generator import generate_music

class MusicGeneratorTests(unittest.TestCase):
    @patch("music_generator.requests.post")
    def test_returns_audio_bytes(self, post):
        response = Mock(status_code=200, content=b"fake-mp3-audio", headers={"content-type": "audio/mpeg"})
        post.return_value = response
        self.assertEqual(generate_music("soft piano", token="test-token"), b"fake-mp3-audio")
        post.assert_called_once()

    def test_empty_prompt_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_music("   ", token="test-token")

    def test_missing_token_is_rejected(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(RuntimeError):
                generate_music("ambient music")

if __name__ == "__main__":
    unittest.main()
