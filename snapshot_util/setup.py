from setuptools import setup, find_packages
import snapshot_tool
# The import from snapshot_tool was not needed here.
setup(
    name="snapshot",
    version="0.1.0",
    author="Your Name",
    description="A simple tool to monitor system resources.",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    install_requires=[
        'psutil',
    ],
    entry_points={
        'console_scripts': [
            'snapshot=snapshot_tool.monitor:run',
        ],
    },
    python_requires='>=3.6',
)
