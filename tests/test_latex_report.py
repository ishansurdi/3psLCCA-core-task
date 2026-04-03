import copy
import os
import tempfile
import unittest

from src.examples.from_dict.Input_global import Input_global
from src.examples.from_dict.example import life_cycle_construction_cost_breakdown
from src.three_ps_lcca_core.core.main import run_full_lcc_analysis


class LatexReportGenerationTests(unittest.TestCase):
    def test_generates_report_at_explicit_path_without_debug_dump(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = os.path.join(temp_dir, "custom_report.tex")

            results = run_full_lcc_analysis(
                copy.deepcopy(Input_global),
                copy.deepcopy(life_cycle_construction_cost_breakdown),
                latex_report=True,
                latex_output_path=output_path,
            )

            self.assertTrue(os.path.exists(output_path))
            self.assertFalse(os.path.exists(os.path.join(temp_dir, "debug")))
            self.assertIn("debug_breakdown", results["initial_stage"])

            with open(output_path, "r", encoding="utf-8") as report_file:
                report_text = report_file.read()

            self.assertIn("\\section{Stage 1: Initial Construction}", report_text)
            self.assertIn("\\section{Summary}", report_text)
            self.assertIn("Life Cycle Cost Analysis Report", report_text)

    def test_uses_default_report_name_in_current_working_directory(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            previous_cwd = os.getcwd()

            try:
                os.chdir(temp_dir)
                run_full_lcc_analysis(
                    copy.deepcopy(Input_global),
                    copy.deepcopy(life_cycle_construction_cost_breakdown),
                    latex_report=True,
                )

                self.assertTrue(os.path.exists(os.path.join(temp_dir, "LCCA_Report.tex")))
                self.assertFalse(os.path.exists(os.path.join(temp_dir, "debug")))
            finally:
                os.chdir(previous_cwd)


if __name__ == "__main__":
    unittest.main()