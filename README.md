# Thermal Imaging for Disease Detection: Mapping Body Temperature Variations

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[![Paper](https://img.shields.io/badge/Paper-Submitted-orange)](https://github.com/yourusername/thermal-imaging-disease-detection)

## 📄 About This Research

This repository contains the research paper, code, and supplementary materials for:

**"Thermal Imaging for Disease Detection: Mapping Body Temperature Variations"**

*Submitted to The Visual Computer*

**Institution:** Department of Computer Science and Engineering, Presidency University, Bengaluru, India

### Abstract

Human body temperature serves as a vital indicator of health, with variations linked to diverse pathological conditions. This study explores the application of thermal imaging and infrared thermography in visualizing body temperature distributions for non-invasive disease detection. We review temperature ranges associated with fevers, hypothermia, infections, inflammatory diseases, and metabolic disorders. Our findings demonstrate the potential of these technologies in fever screening, breast cancer detection, diabetic foot ulcer risk assessment, and rheumatoid arthritis evaluation, highlighting their value in clinical diagnostics.

## 🎯 Key Contributions

- ✅ Comprehensive review of temperature ranges for various pathological conditions

- ✅ Evaluation of thermal imaging and infrared thermography systems  

- ✅ Analysis of clinical applications in disease detection

- ✅ Integration of AI/ML approaches for enhanced diagnostics

- ✅ Review of visualization techniques and computer graphics applications

## 📊 Research Highlights

| Application | Accuracy/Performance |
|------------|---------------------|
| **Fever Screening (COVID-19)** | 60-88% sensitivity |
| **Breast Cancer Detection** | 85-95% sensitivity with CNNs |
| **Diabetic Foot Ulcer Risk** | 2.2°C temperature difference indicator |
| **Rheumatoid Arthritis** | +1.08°C differential in inflamed joints |
| **Sepsis Prediction** | 69% sensitivity, 76% specificity |

## 📚 Repository Contents

### 📄 Paper

- **LaTeX Source**: Complete IEEE conference format paper

- **PDF Version**: Compiled research paper (available after acceptance)

- **Figures**: All thermal imaging figures used in the paper
  - `image1.png` - Full-body thermal imaging scan
  - `image2.png` - Diabetic foot thermal comparison
  - `image3.png` - Facial thermal imaging for fever screening
  - `image4.png` - Multi-person thermal screening
  - See [paper/images/README.md](paper/images/README.md) for detailed descriptions

### 💻 Code

- **Thermal Analysis Tools**: Python scripts for temperature data analysis

- **Visualization Scripts**: Code for generating heat maps and thermal visualizations

- **Data Processing**: Scripts for processing thermal imaging data

### 📖 Documentation

- **Usage Guidelines**: How to use the provided code

- **Citation Information**: How to cite this work

- **Contributing Guidelines**: How to contribute to this research

## 🚀 Getting Started

### Prerequisites

```bash
# Python 3.8 or higher
python --version

# Required packages
pip install numpy pandas matplotlib opencv-python scipy scikit-learn
```

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/thermal-imaging-disease-detection.git
cd thermal-imaging-disease-detection

# Install dependencies
pip install -r requirements.txt
```

### Quick Start

```python
from src.thermal_analysis import ThermalImageAnalyzer

# Initialize analyzer
analyzer = ThermalImageAnalyzer()

# Load thermal image
image = analyzer.load_image('path/to/thermal_image.png')

# Analyze temperature distribution
results = analyzer.analyze_temperature(image)

# Visualize results
analyzer.visualize_heatmap(results)
```

## 📖 Temperature Reference Ranges

### Normal Body Temperature

- **Oral**: 36.5-37.5°C (97.7-99.5°F)

- **Rectal**: 37.0-37.9°C (98.6-100.2°F)

- **Axillary**: 35.9-37.0°C (96.4-98.6°F)

- **Tympanic**: 36.5-37.5°C (97.7-99.5°F)

### Fever Classifications

- **Low-Grade**: 37.3-38.0°C (99.1-100.4°F)

- **Moderate-Grade**: 38.1-39.0°C (100.6-102.2°F)

- **High-Grade**: 39.1-41.0°C (102.4-105.8°F)

- **Hyperpyrexia**: >41.0°C (>105.8°F)

### Disease-Specific Temperature Patterns

- **Rheumatoid Arthritis**: +1.08 to +3.0°C differential

- **Diabetic Neuropathy**: +2.2 to +4.0°C differential

- **Breast Cancer**: +1.5 to +3.0°C at tumor site

- **Inflammatory Conditions**: +0.5 to +2.0°C differential

## 📊 Clinical Applications

### 1. Fever Screening

- Mass screening in airports, hospitals, workplaces

- COVID-19 pandemic response

- Real-time temperature monitoring

### 2. Breast Cancer Detection

- Non-invasive screening tool

- Complementary to mammography

- Early detection of thermal asymmetries

### 3. Diabetic Foot Care

- Risk assessment for ulceration

- Early detection of neuropathy

- Prevention of complications

### 4. Rheumatoid Arthritis Monitoring

- Objective inflammation measurement

- Disease activity assessment

- Treatment response evaluation

### 5. Sepsis Early Detection

- Temperature pattern analysis

- 9-18 hour early warning

- ICU patient monitoring

## 🤖 AI/ML Integration

The research discusses integration with:

- **Deep Learning**: CNNs for thermal image classification

- **Transfer Learning**: ResNet, MobileNet architectures

- **Medical Image Segmentation**: D2U-Net, Cfseg-Net approaches

- **Computer Graphics**: GPU-accelerated rendering for visualization

## 📝 Citation

If you use this work in your research, please cite:

```bibtex
@article{thermal_imaging_2025,
  title={Thermal Imaging for Disease Detection: Mapping Body Temperature Variations},
  author={[Your Name]},
  journal={The Visual Computer},
  year={2025},
  note={Submitted}
}
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](docs/CONTRIBUTING.md) for guidelines.

### How to Contribute

1. Fork the repository

2. Create a feature branch (`git checkout -b feature/AmazingFeature`)

3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)

4. Push to the branch (`git push origin feature/AmazingFeature`)

5. Open a Pull Request

## 👥 Authors

**[Your Name]**

- Institution: Presidency University, Bengaluru, India

- Department: Computer Science and Engineering

- Email: [your.email@presidencyuniversity.in]

## 🙏 Acknowledgments

We acknowledge:

- Researchers who have advanced medical thermography

- Database developers (DBLP, OpenAlex, Semantic Scholar, Google Scholar, ORCiD)

- The Visual Computer journal for consideration of our work

- Open-source community for tools and libraries

## 📚 Related Publications

1. D2U-Net: a dual-path hybrid UNet architecture for precise medical image segmentation. *The Visual Computer*, 2025.

2. Cfseg-Net: context feature extraction network for medical image segmentation. *The Visual Computer*, 2025.

3. DeepSafe: Two-level deep learning approach for disaster victims detection. *Virtual Reality & Intelligent Hardware*, 2025.

4. Artificial intelligence for diabetes care: current and future prospects. *The Lancet Diabetes & Endocrinology*, 2024.

## 📞 Contact

For questions or collaborations:

- 📧 Email: [your.email@presidencyuniversity.in]

- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/thermal-imaging-disease-detection/issues)

- 💬 Discussions: [GitHub Discussions](https://github.com/yourusername/thermal-imaging-disease-detection/discussions)

## 🔗 Links

- [Paper Preprint](https://researchsquare.com/) (Coming soon)

- [Supplementary Materials](docs/)

- [Dataset Information](docs/DATASET.md)

## ⭐ Star History

If you find this work useful, please consider giving it a star! ⭐

---

**Note**: This research is submitted to *The Visual Computer*. The code and materials are provided to facilitate reproducibility and further research in thermal imaging-based disease detection.

