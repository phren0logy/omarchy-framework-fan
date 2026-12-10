"""Run: python3 -m unittest discover tests"""
import re, unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
loader = SourceFileLoader("fan", str(ROOT / "bin/omarchy-framework-fan"))
fan = module_from_spec(spec_from_loader("fan", loader)); loader.exec_module(fan)
UNIT = re.compile(r"^omarchy-framework-fan@[0-9a-f]{6}(-[0-9a-f]{6}){7}\.service$")

BASE = {"accent": "#7aa2f7", "blue": "#7aa2f7"}


class Fan(unittest.TestCase):
    def test_solid_theme_gives_eight_equal_colours(self):
        cs = fan.colours(BASE)
        self.assertEqual(len(cs), 8)
        self.assertEqual(len(set(cs)), 1)

    def test_gradient_is_spread_end_to_end(self):
        cs = fan.colours({**BASE, "hyprland_active_border": "rgba(ff0000ee) rgba(0000ffee) 45deg"})
        self.assertEqual(cs[0], fan.led("#ff0000"))
        self.assertEqual(cs[-1], fan.led("#0000ff"))
        self.assertGreater(len(set(cs)), 2)

    def test_grey_gradient_is_ignored(self):
        self.assertIsNone(fan.gradient({"hyprland_active_border": "rgba(798186ee) rgba(caccccee)"}))

    def test_palette_names_in_gradient(self):
        self.assertEqual(fan.gradient({"red": "#ff0000", "blue": "#0000ff", "hyprland_active_border": "red blue"}),
                         ["#ff0000", "#0000ff"])

    def test_one_colour_is_not_a_gradient(self):
        self.assertIsNone(fan.gradient({"hyprland_active_border": "rgba(ff0000ee)"}))

    def test_unit_name_matches_rule_and_service(self):
        name = f"omarchy-framework-fan@{'-'.join(fan.colours(BASE))}.service"
        self.assertRegex(name, UNIT)
        for f in ("system/50-omarchy-framework-fan.rules.in", "system/omarchy-framework-fan@.service"):
            self.assertIn("{6}(-[0-9a-f]{6}){7}", (ROOT / f).read_text(), f)

    def test_led_stretch_keeps_grey_grey(self):
        r, g, b = (int(fan.led("#808080")[i:i + 2], 16) for i in (0, 2, 4))
        self.assertTrue(r == g == b)


if __name__ == "__main__":
    unittest.main()
