FROM ros:humble-ros-core AS build_stage

# Install build dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    python3-colcon-common-extensions \
    git \
    python3-rosdep \  
    && rm -rf /var/lib/apt/lists/*

# Clone the repositories for the project
WORKDIR /ros2_ws/src
RUN git clone https://bitbucket.org/theconstructcore/g1_description.git