FROM ghcr.io/sloretz/ros:humble-desktop-core AS build_stage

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

# Use /bin/bash for the next RUN command
SHELL ["/bin/bash", "-c"]

# Build the workspace
WORKDIR /ros2_ws
RUN source /ros_entrypoint.sh && colcon build

FROM ghcr.io/sloretz/ros:humble-desktop-core

RUN echo "deb [trusted=yes] https://github.com/qiayuanl/unitree_buildfarm/raw/jammy-humble-amd64/ ./" | tee /etc/apt/sources.list.d/qiayuanl_unitree_buildfarm.list && \
    # echo "yaml https://github.com/qiayuanl/unitree_buildfarm/raw/jammy-humble-amd64/local.yaml humble" | tee /etc/ros/rosdep/sources.list.d/1-qiayuanl_unitree_buildfarm.list && \
    apt-get update && apt-get install -y \
    ros-humble-unitree-description

# Copy the build artifacts from the build stage
COPY --from=build_stage /ros2_ws /ros2_ws

# Set the entrypoint for the runtime container
ENTRYPOINT [ "/ros_entrypoint.sh" ]
CMD [ "bash" ]