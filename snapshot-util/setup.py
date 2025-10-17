from setuptools import setup, find_packages

setup(
    name="snapshot",
    version="0.1.0",
    author="onur atalik",
    author_email="onr5480@gmail.com",
    description="A simple tool to monitor system resources and create snapshots.",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    url="https://github.com/OnurAtal1k/snapshot-util",
    packages=find_packages(),
    install_requires=[
        'psutil',
    ],
    # extras_require bölümü kaldırıldı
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