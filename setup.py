"""Setup script for Resume Evaluator"""

from setuptools import setup, find_packages

setup(
    name="resume-evaluator",
    version="1.0.0",
    author="Your Name",
    description="AI-Powered Resume Evaluation Tool",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'streamlit>=1.28.0',
        'pdfplumber>=0.10.0',
        'spacy>=3.7.0',
        'python-docx>=1.1.0',
        'textract>=1.6.0',
        'scikit-learn>=1.3.0',
    ],
    python_requires='>=3.8',
)