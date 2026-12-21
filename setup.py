# THIS FILE IS EXCLUSIVELY MAINTAINED by the project aedev.project_tpls v0.4.110
""" setup of ae namespace module portion console: console application environment API. """
import pathlib
import sys
from typing import Any
import setuptools


print("SetUp " + __name__ + ": " + sys.executable + str(sys.argv) + f" {sys.path=}")

setup_kwargs: dict[str, Any] = {
    'author': 'AndiEcker',
    'author_email': 'aecker2@gmail.com',
    'classifiers': [
        'Development Status :: 4 - Beta',
        'Natural Language :: English',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.12',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Typing :: Typed',
    ],
    'description': 'ae namespace module portion console: console application environment API',
    'extras_require': {
        'dev': [
            'ae_ae',
            'aedev_project_tpls',
            'anybadge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'types-setuptools',
            'typing',
        ],
        'docs': [],
        'tests': [
            'anybadge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'typing',
            'types-setuptools',
        ],
    },
    'install_requires': [
        'ae_base',
        'ae_literal',
        'ae_system',
        'ae_paths',
        'ae_core',
    ],
    'keywords': [
        'configuration',
        'development',
        'environment',
        'productivity',
    ],
    'license': 'GPL-3.0-or-later',
    'long_description': (pathlib.Path(__file__).parent / 'README.md').read_text(encoding='utf-8'),
    'long_description_content_type': 'text/markdown',
    'name': 'ae_console',
    'package_data': {
        '': [],
    },
    'packages': [
        'ae',
    ],
    'project_urls': {
        'Bug Tracker': 'https://gitlab.com/ae-group/ae_console/-/issues',
        'Documentation': 'https://ae.readthedocs.io/en/latest/_autosummary/ae.console.html',
        'Repository': 'https://gitlab.com/ae-group/ae_console',
        'Source': 'https://ae.readthedocs.io/en/latest/_modules/ae/console.html',
    },
    'python_requires': '>=3.12',
    'url': 'https://gitlab.com/ae-group/ae_console',
    'version': '0.4.100',
    'zip_safe': True,
}

if __name__ == '__main__':
    setuptools.setup(**setup_kwargs)
    ...
