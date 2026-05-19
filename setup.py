from distutils.core import setup
setup(
    name = 'pyemi',
    packages = ['pyemi'],
    package_dir = {'pyemi': ''},
    package_data = {'pyemi': ['drivers/*.yaml']},
    version = '1.0',
    license='MIT',
    description = 'Instrument drivers for EMC regulatory related tests and automation.',
    author = 'Jeremy Chinn',
    author_email = 'jeremychinn88@gmail.com',
    url = 'https://github.com/rocketsaurus/pyemi',
    download_url = 'https://github.com/rocketsaurus/pyemi/archive/v1.0.tar.gz',
    keywords = ['EMC', 'drivers', 'spectrum', 'analyzer', 'signal', 'generator'],
    install_requires=[
        'numpy',
        'pandas',
        'ruamel.yaml',
        'pyvisa'
    ],
    python_requires='>=3.6',
    classifiers=[
        'Development Status :: 4 - Beta',       # Chose either "3 - Alpha", "4 - Beta" or "5 - Production/Stable" as the current state of your package
        'Intended Audience :: Developers',      # Define that your audience are developers
        'Topic :: Software Development :: Build Tools',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
    ],
)
