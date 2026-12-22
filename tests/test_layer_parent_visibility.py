import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from core.annotation import AnnotationMixin
from ui.main_window import MainWindowMixin


class FakeLayerTree:
    def __init__(self, selection=(), row=None, column="#1"):
        self._selection = selection
        self.row = row
        self.column = column
        self.values = {}

    def selection(self):
        return self._selection

    def identify_region(self, _x, _y):
        return "cell"

    def identify_column(self, _x):
        return self.column

    def identify_row(self, _y):
        return self.row

    def item(self, item_id, option=None, **kwargs):
        if "values" in kwargs:
            self.values[item_id] = kwargs["values"]
        return self.values.get(item_id, ())


class LayerParentVisibilityHarness(AnnotationMixin):
    def __init__(self, row, column="#1"):
        self.marker_node = "markers"
        self.sample_node = "samples"
        self.label_node = "labels"
        self.dens_node = "densitometry"
        self.line_node = "lines"
        self.layer_tree = FakeLayerTree(row=row, column=column)
        self.markers = []
        self.samples = []
        self.lane_labels = [{"id": "label-1"}, {"id": "label-2"}]
        self.densitometry_rois = [{"id": "roi-1"}, {"id": "roi-2"}]
        self.item_visibility = {}
        self.item_export_visibility = {}
        self._pre_click_selection = set()
        self._tree_drag_box_borders = []

    def update_layer_panel(self):
        pass

    def redraw_canvas(self):
        pass


class LayerParentVisibilityTests(unittest.TestCase):
    def test_label_parent_visibility_click_toggles_all_children(self):
        app = LayerParentVisibilityHarness("labels")

        MainWindowMixin._tree_drag_end(app, SimpleNamespace(x=1, y=1))

        self.assertEqual(
            app.item_visibility,
            {"label-1": False, "label-2": False},
        )

    def test_densitometry_parent_visibility_click_toggles_all_children(self):
        app = LayerParentVisibilityHarness("densitometry")

        MainWindowMixin._tree_drag_end(app, SimpleNamespace(x=1, y=1))

        self.assertEqual(
            app.item_visibility,
            {"roi-1": False, "roi-2": False},
        )

    def test_label_parent_export_click_toggles_all_children(self):
        app = LayerParentVisibilityHarness("labels", column="#2")

        MainWindowMixin._tree_drag_end(app, SimpleNamespace(x=1, y=1))

        self.assertEqual(
            app.item_export_visibility,
            {"label-1": False, "label-2": False},
        )

    def test_parent_rows_show_aggregate_visibility_controls(self):
        app = LayerParentVisibilityHarness("labels")
        app.item_visibility["label-1"] = False
        app.item_export_visibility["label-2"] = False

        AnnotationMixin._update_layer_parent_visibility(app)

        self.assertEqual(
            app.layer_tree.values["labels"],
            ("🚫", "☐", "", ""),
        )
        self.assertEqual(
            app.layer_tree.values["densitometry"],
            ("👁", "", "", ""),
        )


if __name__ == "__main__":
    unittest.main()
