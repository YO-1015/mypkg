#!/bin/bash -xv
# SPDX-FileCopyrightText: 2026 Yuya OKino
# SPDX-License-Identifier: BSD-3-Clause
dir=~
[ "$1" != "" ] && dir="$1"   #引数があったらそこをros2_wsのある場所にする
cd $dir/ros2_ws
source /opt/ros/jazzy/setup.bash
colcon build
source install/setup.bash
export PYTHONPATH=$dir/ros2_ws/install/mypkg/lib/python3.12/site-packages:$PYTHONPATH
timeout 10 ros2 run mypkg cit_bus_rp > /tmp/mypkg.log 2>&1 &
sleep 2
ros2 run mypkg cit_bus_rc 津田沼 >> /tmp/mypkg.log 2>&1
cat /tmp/mypkg.log
cat /tmp/mypkg.log | grep '津田沼発の次のバス:'
