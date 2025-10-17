from setuptools import setup, find_packages

setup(
    name="snapshot",
    version="0.1.0",
    author="Onur Atalık",
    author_email="onr5480@gmail.com",
    description="A simple tool to monitor system resources and create snapshots.",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    url="https://github.com/your_username/snapshot-util",
    packages=find_packages(),
    install_requires=[
        'psutil',
    ],
    # ADD THIS SECTION FOR TEST DEPENDENCIES
    extras_require={
        'test': [
            'pytest',    # Assuming you are using pytest
            'freezegun'
        ]
    },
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