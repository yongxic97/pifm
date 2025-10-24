# PIFM-VTS-ADO

This is the project folder of PIFM-VTS-ADO (Physical interactive foundation model: visual tactile sensing for arbitrary deformable objects).

Copyright (c) 2025, Yongxi Cao

## Software stack and assumptions

The `ROS2` workspace contains perception, control, and demonstrations.

### Software

```plain
spot_ws/
├── src/
│   ├── perception/
│   │   ├── yolo_ros/                 # ROS2 wrapper for YOLOv8/v11 (object detection)
│   │   ├── mobilesam_ros/            # ROS2 wrapper for MobileSAM (segmentation)
│   │   ├── pointnet2_ros/            # ROS2 node for PointNet++ inference on point clouds

```

- **Perception:** MobileSAM (`spot_perception/mobilesam_ros`),

### Assumptions

1. A spot and appropriate scene (as described per demo) are configured properly, either in real world or a compatible simulator (e.g., NVIDIA Issac Sim).
2. Required sensor and proprioceptive data are being published by some other `ROS2` softwares other than this codebase. For example, at ARL, the sensor topics are automatically published when the Spot is booted; In Issac Sim, the data should be bridged from the simulator.

## Docker

The `ROS2` software should run in the accessary docker.

### Env spec (docker)

- ROS2 Humble
- CUDA: 11.6
- Nvidia Driver: 580

### Build

Build the docker image from our dockerfile (at `./pifm` directory).

```bash
docker build -t spot_ros2:humble -f docker/Dockerfile .
```

#### Changing Env

When we want to add new dependencies or change anything, change the Dockerfile or requirements.txt and rebuild.

### Run

- Run a docker container

```bash
docker run -it --rm --name pifm\
  --network host --runtime=nvidia --gpus all\
  -v /home/yongxi/projects/pifm/pifm_ros2_ws:/root/spot_ws \
  spot_ros2:humble
```

- Run a docker container (not killed after `exit`)

```bash
docker run -dit --rm --name pifm\
  --network host --runtime=nvidia --gpus all\
  -v /home/yongxi/projects/pifm/pifm_ros2_ws:/root/spot_ws \
  spot_ros2:humble
```

- Create a new bash terminal of the container

```bash
docker exec -it pifm bash
```

- Stop the container (shutdown)

```bash
docker stop pifm
```

- Stop the container (force quit)

```bash
docker kill pifm
```

- List running containers

```bash
docker ps
```

## Demo notes

We need a wide set of tasks to collect data. Below is the plan of such efforts.

### Simulator

#### NVIDIA Issac Sim

1. **PokingBody:** A spot grasps a swimming noodle and pokes at a rigid (1a) or deformable (1b) object with a fixed trajectory, motion controlled with a position/force/impedance controller (1a/b-i/ii/iii).

2. **Poking&Placing:** A spot firstly grasps a swimming noodle and determine if surfaces are solid or not for puting another object on them. Then based on the judgement, put the object somewhere (Success placement: 2a; Failed placement: 2b).

3. **PokingSand:** A spot grasps a swimming noodle and pokes at a box of sand with a fixed trajectory, motion controlled with a position/force/impedance controller.

4. **Scooping Ice-cream:** A Franka panda uses a plastic (deformable) spoon to scoop a piece of ice cream out of the box.

5. **Excavating rock:** A spot excavates in a pool of sand (particle) to get a rock out.

### Real world

## Testing notes

1. Minimal MobileSAM node requires `/camera/color/image_raw`.
