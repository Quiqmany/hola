
from setuptools import setup, Extension
from Cython.Build import cythonize

extensiones = [
    Extension(
        name="huffman_cython",
        sources=["huffman_cython.pyx"]
    )
]

setup(
    name="huffman_cython",
    ext_modules=cythonize(
        extensiones,
        compiler_directives={"language_level": "3"}
    )
)
