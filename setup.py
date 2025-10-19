from setuptools import setup, find_packages

setup(
    name="snapshot",  # The name of your tool
    version="0.1.0",  # A version number
    packages=find_packages(),  # Automatically find the 'snapshot_tool' package
    
    # This is the crucial line that fixes the 'psutil' error.
    # It tells pip to install psutil when it installs your package.
    install_requires=[
        'psutil',
    ],
    
    # This creates the command-line command 'snapshot'
    # that runs the 'main' function from your 'monitor.py' file.
    entry_points={
        'console_scripts': [
            'snapshot = snapshot_tool.monitor:main',
        ],
    },
)