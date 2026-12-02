import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="jupyters3",
    version="0.1.2",
    author="Department for International Trade - WebOps",
    author_email="webops@digital.trade.gov.uk",
    description="Jupyter Notebook Contents Manager for AWS S3",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/uktrade/jupyters3",
    packages=setuptools.find_packages(),
    python_requires=">=3.8",
    # No install_requires on purpose: images install this with
    # "pip install --upgrade --force-reinstall", which would then reinstall
    # jupyter_server, tornado and all their dependencies at the latest
    # version. Needs jupyter_server, nbformat, tenacity and tornado>=6
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
