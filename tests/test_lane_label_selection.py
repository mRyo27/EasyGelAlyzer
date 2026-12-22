import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from core.annotation import AnnotationMixin
from ui.main_window import MainWindowMixin


class FakeCanvas:
    def __init__(self):
        self.items = {}
        self.rectangles = []
        self.lowered = []

    def create_text(self, *args, tags=(), **kwargs):
        item_id = len(self.items) + 1
        self.items[item_id] = {"bbox": (40, 20, 80, 40), "tags": tags}
        return item_id

    def find_withtag(self, tag):
        return [
            item_id for item_id, item in self.items.items()
            if tag in item["tags"]
        ]

    def bbox(self, item_id):
        return self.items[item_id]["bbox"]

    def create_rectangle(self, *coords, **kwargs):
        self.rectangles.append((coords, kwargs))
        item_id = len(self.items) + 1
        self.items[item_id] = {"bbox": coords, "tags": kwargs.get("tags", ())}
        return item_id

    def tag_lower(self, item_id, below):
        self.lowered.append((item_id, below))


class LaneLabelHarness(AnnotationMixin):
    def __init__(self, labels, selected=()):
        self.canvas = FakeCanvas()
        self.lane_labels = labels
        self.item_visibility = {}
        self._current_label_selections = list(selected)
        self.zoom_scale = 1.0
        self.pan_y = 0.0
        self.start_line_y = None
        self.lane_label_font_size = 11

    def image_to_canvas_coords(self, x, y):
        return x, y

    def _get_label_color(self, name):
        return "#34C759"

    def _lane_label_display_text(self, label):
        return label["name"]


class LaneLabelSelectionTests(unittest.TestCase):
    def setUp(self):
        self.label = {
            "id": "sample-label",
            "type": "sample",
            "name": "Control",
            "x": 60,
            "drag_offset_y": -30,
            "font_size": 11,
        }

    def test_canvas_hit_uses_label_text_bounds_and_visibility(self):
        app = LaneLabelHarness([self.label])
        app.canvas.items[1] = {
            "bbox": (40, 20, 80, 40),
            "tags": ("lane_label_sample-label",),
        }

        self.assertIs(app._find_lane_label_hit(42, 22), self.label)
        self.assertIs(app._find_lane_label_hit(30, 30), None)

        app.item_visibility[self.label["id"]] = False
        self.assertIs(app._find_lane_label_hit(42, 22), None)

    def test_clicking_canvas_label_selects_it_for_drag_and_size_controls(self):
        app = LaneLabelHarness([self.label])
        app.original_image = SimpleNamespace(size=(100, 100))
        app.active_mode = "none"
        app.markers = []
        app.samples = []
        app.start_line_y = None
        app.end_line_y = None
        app.canvas_to_image_coords = lambda x, y: (float(x), float(y))
        selected = []
        app.layer_tree = SimpleNamespace(selection_set=selected.append)
        app.canvas.items[1] = {
            "bbox": (40, 20, 80, 40),
            "tags": ("lane_label_sample-label",),
        }

        AnnotationMixin.on_left_press(app, SimpleNamespace(x=50, y=30))

        self.assertEqual(selected, [self.label["id"]])
        self.assertEqual(app.active_mode, "drag_lane_label")
        self.assertEqual(app.drag_target, self.label["id"])

    def test_selected_canvas_label_gets_visible_selection_box(self):
        app = LaneLabelHarness([self.label], selected=[self.label["id"]])

        app._draw_lane_labels()

        self.assertEqual(len(app.canvas.rectangles), 1)
        coords, options = app.canvas.rectangles[0]
        self.assertEqual(coords, (36, 17, 84, 43))
        self.assertEqual(options["outline"], "#007AFF")
        self.assertEqual(len(app.canvas.lowered), 1)

    def test_font_size_slider_updates_selected_label(self):
        class FakeTree:
            def __init__(self):
                self.values = ("visible", "export", "", "11 pt")

            def item(self, item_id, option=None, **kwargs):
                if kwargs:
                    self.values = kwargs["values"]
                return self.values

        label = dict(self.label)
        app = SimpleNamespace(
            _current_label_selections=[label["id"]],
            lane_labels=[label],
            layer_tree=FakeTree(),
            _selected_label_font_label=SimpleNamespace(config=lambda **kwargs: None),
            redraw_canvas=lambda: None,
        )

        AnnotationMixin._on_selected_label_font_size_change(app, "18")

        self.assertEqual(label["font_size"], 18)
        self.assertEqual(app.layer_tree.values[3], "18 pt")

    def test_root_click_keeps_canvas_label_selection(self):
        canvas = object()
        tree = SimpleNamespace(selection_remove=lambda selection: self.fail("selection was cleared"))
        app = SimpleNamespace(
            canvas=canvas,
            layer_tree=tree,
            active_mode="drag_lane_label",
        )

        MainWindowMixin._on_root_click(app, SimpleNamespace(widget=canvas))


if __name__ == "__main__":
    unittest.main()
