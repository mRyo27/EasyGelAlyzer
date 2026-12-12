import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from core.densitometry import DensitometryMixin
from core.pdf_export import PDFExportMixin
from matplotlib.figure import Figure
from PIL import Image
from common import T


class ProfileExportHarness(PDFExportMixin, DensitometryMixin):
    densitometry_rois = [{
        "name": "MW Markers",
        "profile": [1.0, 2.0],
        "corrected": [0.0, 1.0],
    }]
    markers = []
    samples = []
    mode = "protein"

    def _calculate_densitometry_profile(self, roi):
        return {
            "profile": roi["profile"],
            "corrected": roi["corrected"],
        }

    def _render_pdf_annotation_image(self, options):
        color = "white" if options.get("no_margin") else "black"
        return Image.new("RGB", (4, 4), color)

    def _recalculate_densitometry(self):
        pass

    def _render_lane_comparison_image(self, show_guides=True):
        return Image.new("RGB", (4, 4), "white") if show_guides else None


class PDFExportTests(unittest.TestCase):
    def test_densitometry_profiles_use_translated_roi_name(self):
        ax = Figure().subplots()

        ProfileExportHarness()._draw_pdf_densitometry_profiles(ax)

        legend_labels = [text.get_text() for text in ax.get_legend().get_texts()]
        self.assertEqual(legend_labels, [T("marker_node")])

    def test_pdf_export_with_densitometry_profiles_completes(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "analysis.pdf"

            ProfileExportHarness()._write_analysis_pdf(
                str(output_path), {"include_extra": True}
            )

            self.assertTrue(output_path.is_file())
            self.assertTrue(output_path.read_bytes().startswith(b"%PDF-"))


if __name__ == "__main__":
    unittest.main()
