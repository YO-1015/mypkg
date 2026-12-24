#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Yuya Okino
# SPDX-License-Identifier: BSD-3-Clause

import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'mypkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Okino Yuya',
    maintainer_email='s25c1020kz@chibatech.ac.jp',
    description='CIT 2026 winter shuttle bus timetable service package',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'cit_bus_rp = mypkg.cit_bus_rp:main',
            'cit_bus_rc = mypkg.cit_bus_rc:main',
        ],
    },
)
