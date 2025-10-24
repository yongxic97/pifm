# ===========================================================
# === Stage 1 : Base ROS2 + System Dependencies ============
# ===========================================================
FROM osrf/ros:humble-desktop-full AS base

SHELL ["/bin/bash", "-c"]
ENV DEBIAN_FRONTEND=noninteractive

# System + build tools
RUN apt-get update && apt-get install -y \
    python3-pip python3-colcon-common-extensions \
    build-essential git wget curl vim \
    libgl1-mesa-glx libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Python deps (perception, ML)
COPY docker/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

WORKDIR /root/spot_ws

# Add NVIDIA CUDA repository
RUN apt-get update && apt-get install -y wget gnupg ca-certificates && \
    wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-keyring_1.1-1_all.deb && \
    dpkg -i cuda-keyring_1.1-1_all.deb && \
    apt-get update

# --- Add CUDA runtime utilities ---
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        nvidia-cuda-toolkit \
        nvidia-utils-580 \
        && rm -rf /var/lib/apt/lists/*

# --- Force CUDA 12.8 installation and remove older versions ---
RUN apt-get purge -y 'cuda*' 'nvidia-cuda-toolkit' || true && \
    apt-get autoremove -y && \
    apt-get update && apt-get install -y wget gnupg ca-certificates && \
    wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-keyring_1.1-1_all.deb && \
    dpkg -i cuda-keyring_1.1-1_all.deb && \
    apt-get update && \
    apt-get install -y cuda-toolkit-12-8 && \
    rm -rf /var/lib/apt/lists/*

RUN ln -sf /usr/local/cuda-12.8 /usr/local/cuda
ENV PATH=/usr/local/cuda/bin:${PATH}
ENV LD_LIBRARY_PATH=/usr/local/cuda/lib64:${LD_LIBRARY_PATH}


# ===========================================================
# === Stage 2 : Build Workspace =============================
# ===========================================================
FROM base AS builder

# Copy only src/ for caching
COPY pifm_ros2_ws/src ./src
RUN source /opt/ros/humble/setup.bash && \
    colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=Release

# ===========================================================
# === Stage 3 : Runtime Image ===============================
# ===========================================================
FROM base AS runtime

# Copy built artifacts
COPY --from=builder /root/spot_ws /root/spot_ws

# Set up environment
RUN echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc \
 && echo "source /root/spot_ws/install/setup.bash" >> ~/.bashrc

WORKDIR /root/spot_ws

# Copy entrypoint script
COPY docker/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
CMD ["bash"]
