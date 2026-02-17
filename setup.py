from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="my-bencode",
    version="0.1.0",
    author="Aleks1331V",
    description="Bencode encoder/decoder for BitTorrent format",
    url="https://github.com/Aleks1331V/My-Bencode",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
)