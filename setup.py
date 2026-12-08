# -*- coding: utf-8 -*-
#!/usr/bin/env python
#

from setuptools import setup, find_packages
import pathlib

try:
	from wheel.bdist_wheel import bdist_wheel as _bdist_wheel
	class bdist_wheel(_bdist_wheel):
		def finalize_options(self):
			_bdist_wheel.finalize_options(self)
			self.root_is_pure = False
except ImportError:
	bdist_wheel = None

here = pathlib.Path(__file__).parent.resolve()

long_description = (here / "README.md").read_text(encoding="utf-8")

setup(
	name="arch14cz_backend",
	version="1.0.3",
	description="Backend interface for Arch14CZ - the database of archaeological radiocarbon dates of the Czech Republic",
	long_description=long_description,
	long_description_content_type="text/markdown",
	url="https://github.com/ARUP-CAS/aiscr-arch14cz-backend",
	author="Peter Demján",
	author_email="peter.demjan@gmail.com",
	classifiers=[
		"Development Status :: 5 - Production/Stable",
		"Intended Audience :: Science/Research",
		"Topic :: Database",
		"License :: OSI Approved :: MIT",
		"Programming Language :: Python :: 3.10",
		"Operating System :: Microsoft :: Windows :: Windows 10",
	],
	keywords="database, archaeology, radiocarbon, chronology, Czech",
	package_dir={"": "src"},
	packages=find_packages(where="src"),
	package_data={"arch14cz_backend": ["data/*", "res/*.svg"]},
	python_requires=">=3.10, <4",
	install_requires=[
		'deposit>=1.6.64, <2',
		'deposit_gui>=1.6.64, <2',
		'PySide6>=6.7, <6.8',
		'matplotlib>=3.7.0, <4',
	],
	cmdclass={'bdist_wheel': bdist_wheel},
)
