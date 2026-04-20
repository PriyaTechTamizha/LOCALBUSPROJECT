from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="bus-crowd-prediction",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A machine learning system for predicting bus crowd levels",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/bus-crowd-prediction",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.24.3",
        "pandas>=2.0.3",
        "scikit-learn>=1.3.0",
        "tensorflow>=2.13.0",
        "matplotlib>=3.7.2",
        "flask>=2.3.2",
    ],
)
