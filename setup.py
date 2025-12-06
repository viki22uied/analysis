from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="thermal-imaging-disease-detection",
    version="1.0.0",
    author="[Your Name]",
    author_email="your.email@presidencyuniversity.in",
    description="Thermal imaging analysis tools for disease detection",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/thermal-imaging-disease-detection",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.21.0",
        "pandas>=1.3.0",
        "matplotlib>=3.4.0",
        "opencv-python>=4.5.0",
        "scipy>=1.7.0",
        "scikit-learn>=0.24.0",
        "pillow>=8.3.0",
        "seaborn>=0.11.0",
        "tqdm>=4.62.0",
    ],
    keywords="thermal imaging, medical imaging, disease detection, thermography, infrared, health monitoring",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/thermal-imaging-disease-detection/issues",
        "Source": "https://github.com/yourusername/thermal-imaging-disease-detection",
        "Documentation": "https://github.com/yourusername/thermal-imaging-disease-detection#readme",
    },
)

