#!/bin/bash
set -e

# ===== Source ROS2 and workspace setup =====
if [ -f "/opt/ros/humble/setup.bash" ]; then
    source /opt/ros/humble/setup.bash
fi

if [ -f "/root/spot_ws/install/setup.bash" ]; then
    source /root/spot_ws/install/setup.bash
fi

# ===== Optional: set up useful defaults =====
export ROS_DOMAIN_ID=${ROS_DOMAIN_ID:-0}
export RMW_IMPLEMENTATION=${RMW_IMPLEMENTATION:-rmw_fastrtps_cpp}
export ROS_LOCALHOST_ONLY=${ROS_LOCALHOST_ONLY:-0}

# ===== Print confirmation =====
clear
echo "✅ ROS2 environment ready"
echo "ROS_DISTRO=$ROS_DISTRO"
echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID"
echo "Workspace: /root/spot_ws"
echo "------------------------------------"
echo "This is the docker container for the PIFM-VTS-ADO project."
echo "  Copyright (c) 2025, Yongxi Cao"
echo "  Aalto Robot Learning"
echo "------------------------------------"


# ===== Execute container command =====
exec "$@"
