from setuptools import setup, find_packages

setup(
    name="snapshot",
    version="0.1.0",
    author="Your Name", # Kendi adınızı yazabilirsiniz
    author_email="your.email@example.com", # Kendi e-postanızı yazabilirsiniz
    description="A simple tool to monitor system resources and create snapshots.",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    url="https://github.com/your_username/snapshot-util", # Projenizin URL'si
    packages=find_packages(),
    install_requires=[
        'psutil',
    ],
    entry_points={
        'console_scripts': [
            'snapshot=snapshot_tool.monitor:run',
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)