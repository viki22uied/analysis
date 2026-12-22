"""
Thermal Image Analysis Tools

For: Thermal Imaging for Disease Detection Research

Institution: Presidency University, Bengaluru, India
"""
import cv2
import numpy as np
import matplotlib.pyplot as plt
from scipy import ndimage
from typing import Tuple, Dict, Optional

COLORMAPS = {
    'jet': cv2.COLORMAP_JET,
    'hot': cv2.COLORMAP_HOT,
    'rainbow': cv2.COLORMAP_RAINBOW,
}

class ThermalImageAnalyzer:
    """
    A comprehensive thermal image analysis toolkit for disease detection.
    Implements temperature extraction, heat mapping, and anomaly detection.
    """
    
    def __init__(self, temp_range: Tuple[float, float] = (20.0, 40.0)):
        """
        Initialize the thermal analyzer.
        
        Args:
            temp_range: Temperature range in Celsius (min, max)
        """
        self.temp_min, self.temp_max = temp_range
        self.temp_range = temp_range
        
    def load_image(self, image_path: str) -> np.ndarray:
        """
        Load thermal image from file.
        
        Args:
            image_path: Path to thermal image file
            
        Returns:
            Loaded image as numpy array
        """
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Could not load image from {image_path}")
        return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    def extract_temperature_map(self, image: np.ndarray, 
                               colormap: str = 'jet') -> np.ndarray:
        """
        Extract temperature values from thermal image.
        Assumes image uses standard thermal colormap.
        
        Args:
            image: Input thermal image
            colormap: Colormap type ('jet', 'hot', 'rainbow')
            
        Returns:
            Temperature map as 2D array
        """
        if colormap not in COLORMAPS:
            raise ValueError(f"Unknown colormap {colormap!r}, use one of {sorted(COLORMAPS)}")

        # Build the 256 colors of the colormap, from coldest to hottest
        ramp = np.arange(256, dtype=np.uint8).reshape(-1, 1)
        palette = cv2.applyColorMap(ramp, COLORMAPS[colormap])[:, 0, ::-1].astype(np.float32)

        # Match each distinct color in the image to the nearest color in the colormap
        colors, inverse = np.unique(image.reshape(-1, 3), axis=0, return_inverse=True)
        levels = np.empty(len(colors), dtype=np.float32)
        for start in range(0, len(colors), 4096):
            part = colors[start:start + 4096].astype(np.float32)
            distance = ((part[:, None, :] - palette[None, :, :]) ** 2).sum(axis=2)
            levels[start:start + 4096] = distance.argmin(axis=1)

        gray = levels[inverse.reshape(-1)].reshape(image.shape[:2])
        temp_map = (gray / 255.0) * (self.temp_max - self.temp_min) + self.temp_min
        
        return temp_map
    
    def detect_fever(self, temp_map: np.ndarray, 
                    threshold: float = 37.5) -> Tuple[bool, float, np.ndarray]:
        """
        Detect fever based on temperature threshold.
        
        Args:
            temp_map: Temperature map array
            threshold: Fever threshold in Celsius (default: 37.5°C)
            
        Returns:
            Tuple of (fever_detected, max_temp, fever_mask)
        """
        max_temp = np.max(temp_map)
        fever_detected = max_temp >= threshold
        fever_mask = temp_map >= threshold
        
        return fever_detected, max_temp, fever_mask
    
    def calculate_temperature_differential(self, temp_map: np.ndarray,
                                          region1: Tuple[int, int, int, int],
                                          region2: Tuple[int, int, int, int]) -> float:
        """
        Calculate temperature differential between two regions.
        Useful for detecting asymmetries (e.g., breast cancer, arthritis).
        
        Args:
            temp_map: Temperature map array
            region1: (x1, y1, x2, y2) coordinates of first region
            region2: (x1, y1, x2, y2) coordinates of second region
            
        Returns:
            Temperature differential in Celsius
        """
        x1_1, y1_1, x2_1, y2_1 = region1
        x1_2, y1_2, x2_2, y2_2 = region2
        
        temp1 = np.mean(temp_map[y1_1:y2_1, x1_1:x2_1])
        temp2 = np.mean(temp_map[y1_2:y2_2, x1_2:x2_2])
        
        return abs(temp1 - temp2)
    
    def detect_hot_spots(self, temp_map: np.ndarray,
                        std_threshold: float = 2.0) -> np.ndarray:
        """
        Detect temperature anomalies (hot spots).
        Useful for detecting inflammation or tumors.
        
        Args:
            temp_map: Temperature map array
            std_threshold: Number of standard deviations above mean
            
        Returns:
            Binary mask of hot spots
        """
        mean_temp = np.mean(temp_map)
        std_temp = np.std(temp_map)
        threshold = mean_temp + (std_threshold * std_temp)
        
        hot_spots = temp_map > threshold
        
        # Remove small isolated points (noise)
        hot_spots = ndimage.binary_opening(hot_spots, structure=np.ones((3,3)))
        
        return hot_spots
    
    def analyze_temperature(self, image: np.ndarray) -> Dict:
        """
        Comprehensive temperature analysis of thermal image.
        
        Args:
            image: Input thermal image
            
        Returns:
            Dictionary containing analysis results
        """
        temp_map = self.extract_temperature_map(image)
        
        results = {
            'mean_temperature': np.mean(temp_map),
            'max_temperature': np.max(temp_map),
            'min_temperature': np.min(temp_map),
            'std_temperature': np.std(temp_map),
            'temperature_map': temp_map,
            'fever_detected': np.max(temp_map) >= 37.5,
            'hypothermia_risk': np.min(temp_map) <= 35.0
        }
        
        # Detect hot spots
        results['hot_spots'] = self.detect_hot_spots(temp_map)
        results['num_hot_spots'] = int(ndimage.label(results['hot_spots'])[1])
        
        return results
    
    def visualize_heatmap(self, temp_map: np.ndarray, 
                         title: str = "Temperature Distribution",
                         save_path: Optional[str] = None) -> None:
        """
        Visualize temperature map as heatmap.
        
        Args:
            temp_map: Temperature map array
            title: Plot title
            save_path: Optional path to save figure
        """
        plt.figure(figsize=(10, 8))
        
        im = plt.imshow(temp_map, cmap='jet', vmin=self.temp_min, vmax=self.temp_max)
        plt.colorbar(im, label='Temperature (°C)')
        plt.title(title, fontsize=16, fontweight='bold')
        plt.axis('off')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def visualize_analysis(self, results: Dict, 
                          save_path: Optional[str] = None) -> None:
        """
        Create comprehensive visualization of analysis results.
        
        Args:
            results: Results dictionary from analyze_temperature()
            save_path: Optional path to save figure
        """
        fig, axes = plt.subplots(1, 3, figsize=(18, 6))
        
        # Temperature map
        im1 = axes[0].imshow(results['temperature_map'], cmap='jet', 
                            vmin=self.temp_min, vmax=self.temp_max)
        axes[0].set_title('Temperature Map', fontsize=14, fontweight='bold')
        axes[0].axis('off')
        plt.colorbar(im1, ax=axes[0], label='Temperature (°C)')
        
        # Hot spots
        axes[1].imshow(results['temperature_map'], cmap='gray', alpha=0.5)
        axes[1].imshow(results['hot_spots'], cmap='Reds', alpha=0.7)
        axes[1].set_title(f"Hot Spots (n={results['num_hot_spots']})", 
                         fontsize=14, fontweight='bold')
        axes[1].axis('off')
        
        # Temperature histogram
        axes[2].hist(results['temperature_map'].flatten(), bins=50, 
                    color='steelblue', alpha=0.7, edgecolor='black')
        axes[2].axvline(results['mean_temperature'], color='red', 
                       linestyle='--', linewidth=2, label='Mean')
        axes[2].axvline(37.5, color='orange', linestyle='--', 
                       linewidth=2, label='Fever Threshold')
        axes[2].set_xlabel('Temperature (°C)', fontsize=12)
        axes[2].set_ylabel('Frequency', fontsize=12)
        axes[2].set_title('Temperature Distribution', fontsize=14, fontweight='bold')
        axes[2].legend()
        axes[2].grid(alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def classify_condition(self, results: Dict) -> str:
        """
        Classify health condition based on temperature analysis.
        
        Args:
            results: Results dictionary from analyze_temperature()
            
        Returns:
            Classification string
        """
        max_temp = results['max_temperature']
        min_temp = results['min_temperature']
        
        if max_temp >= 41.0:
            return "HYPERPYREXIA - Medical Emergency"
        elif max_temp >= 39.1:
            return "HIGH-GRADE FEVER - Severe infection/inflammation"
        elif max_temp >= 38.1:
            return "MODERATE-GRADE FEVER - Active infection"
        elif max_temp >= 37.3:
            return "LOW-GRADE FEVER - Early infection indicator"
        elif min_temp < 35.0:
            if min_temp < 28.0:
                return "SEVERE HYPOTHERMIA - Life-threatening emergency"
            elif min_temp < 32.0:
                return "MODERATE HYPOTHERMIA - Serious organ dysfunction"
            else:
                return "MILD HYPOTHERMIA - Reduced metabolism"
        else:
            return "NORMAL TEMPERATURE RANGE"

# Example usage and demonstration
if __name__ == "__main__":
    print("=" * 80)
    print("Thermal Image Analysis Toolkit")
    print("For: Thermal Imaging for Disease Detection Research")
    print("Institution: Presidency University, Bengaluru, India")
    print("=" * 80)
    
    # Initialize analyzer
    analyzer = ThermalImageAnalyzer(temp_range=(20.0, 42.0))
    
    # Example temperature data simulation
    print("\n📊 Example Analysis:")
    print("-" * 80)
    
    # Simulate a thermal image: skin at 34°C with one warm area at 38.5°C
    temps = np.full((480, 640), 34.0)
    temps[200:280, 280:360] = 38.5
    levels = ((temps - 20.0) / 22.0 * 255).astype(np.uint8)
    simulated_image = cv2.cvtColor(cv2.applyColorMap(levels, cv2.COLORMAP_JET), cv2.COLOR_BGR2RGB)
    
    # Analyze
    results = analyzer.analyze_temperature(simulated_image)
    
    print(f"Mean Temperature: {results['mean_temperature']:.2f}°C")
    print(f"Max Temperature: {results['max_temperature']:.2f}°C")
    print(f"Min Temperature: {results['min_temperature']:.2f}°C")
    print(f"Fever Detected: {results['fever_detected']}")
    print(f"Hot Spots Found: {results['num_hot_spots']}")
    
    classification = analyzer.classify_condition(results)
    print(f"\n🏥 Classification: {classification}")
    
    print("\n" + "=" * 80)
    print("✅ Toolkit initialized successfully!")
    print("=" * 80)

