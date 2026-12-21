from unittest import TestCase

from media_bot.triggers import folder_for


class TriggerTests(TestCase):
    def test_whole_words(self):
        self.assertEqual(folder_for("MEOW!"), "Meow")
        self.assertEqual(folder_for("meowmale"), "FemBoy")
        self.assertIsNone(folder_for("meowing"))
