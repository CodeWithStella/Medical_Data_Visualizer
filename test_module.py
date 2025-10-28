import unittest
from medical_data_visualizer import draw_cat_plot, draw_heat_map
import matplotlib
matplotlib.use("Agg")  # prevents opening GUI windows during testing

class TestMedicalDataVisualizer(unittest.TestCase):
    
    def test_draw_cat_plot(self):
        """Test that draw_cat_plot returns a figure object"""
        fig = draw_cat_plot()
        self.assertIsNotNone(fig, "draw_cat_plot should return a matplotlib Figure")
        self.assertTrue(hasattr(fig, 'savefig'), "Returned object should be a matplotlib Figure")
    
    def test_draw_heat_map(self):
        """Test that draw_heat_map returns a figure object"""
        fig = draw_heat_map()
        self.assertIsNotNone(fig, "draw_heat_map should return a matplotlib Figure")
        self.assertTrue(hasattr(fig, 'savefig'), "Returned object should be a matplotlib Figure")
    
    def test_csv_exists(self):
        """Test that the medical_examination.csv file exists"""
        import os
        self.assertTrue(os.path.exists("medical_examination.csv"), "medical_examination.csv should exist")

if __name__ == "__main__":
    unittest.main()
