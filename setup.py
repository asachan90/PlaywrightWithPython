from setuptools import setup, find_packages
# pip install -e .
setup(
    name="Automation",
    packages=find_packages("src"),
    package_dir={"": "src"},
)
