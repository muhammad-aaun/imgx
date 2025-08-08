from setuptools import setup # type: ignore

setup(
    name='imgx',
    version='1.0',
    py_modules=['imgx_cli'],
    install_requires=[
        'questionary',
        'pyfiglet',
        'rich',
        'Pillow',  
    ],
    entry_points={
        'console_scripts': [
            'imgx = imgx_cli:main',
        ],
    },
)
