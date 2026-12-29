# Summary

Dimensional是开源通用机器人操作系统，以运行时、SDK与操作系统支持导航、操作、感知、空间记忆与Agentic控制，覆盖人形、四足、机械臂、无人机等硬件；Agent可调用原语完成实时经典任务，并用VLA/LLM/前沿模型执行学习策略，还提供托管或本地遥操作与数据管理，内置CLI、Blueprint、MCP、dimTELE WebRTC远程遥操作与Zenoh/LCM/DDS/ROS2传输。

Source: https://github.com/dimensionalOS/dimos


---

![banner_bordered_trimmed](https://private-user-images.githubusercontent.com/17692058/549231584-64f13b39-da06-4f58-add0-cfc44f04db4e.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTcwNTgxMjksIm5iZiI6MTc5NzA1NzgyOSwicGF0aCI6Ii8xNzY5MjA1OC81NDkyMzE1ODQtNjRmMTNiMzktZGEwNi00ZjU4LWFkZDAtY2ZjNDRmMDRkYjRlLnBuZz9YLUFtei1BbGdvcml0aG09QVdTNC1ITUFDLVNIQTI1NiZYLUFtei1DcmVkZW50aWFsPUFLSUFWQ09EWUxTQTUzUFFLNFpBJTJGMjAyNjEyMTIlMkZ1cy1lYXN0LTElMkZzMyUyRmF3czRfcmVxdWVzdCZYLUFtei1EYXRlPTIwMjYxMjEyVDA2NDM0OVomWC1BbXotRXhwaXJlcz0zMDAmWC1BbXotU2lnbmF0dXJlPTM3YjI0ZWUzYTZhZjg3MTcwNGU5MDQ1YTQzODMzNTU5NmVjN2FhNWM0NTFiNTA1MWQwMTIyZjExODg3Nzc3YTImWC1BbXotU2lnbmVkSGVhZGVycz1ob3N0JnJlc3BvbnNlLWNvbnRlbnQtdHlwZT1pbWFnZSUyRnBuZyJ9.Wj3wsL15u1l7G1aTJtxJMge0WM6058righxlN5nZZ1U)


![banner_bordered_trimmed](https://private-user-images.githubusercontent.com/17692058/549231584-64f13b39-da06-4f58-add0-cfc44f04db4e.png?jwt=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJnaXRodWIuY29tIiwiYXVkIjoicmF3LmdpdGh1YnVzZXJjb250ZW50LmNvbSIsImtleSI6ImtleTUiLCJleHAiOjE3OTcwNTgxMjksIm5iZiI6MTc5NzA1NzgyOSwicGF0aCI6Ii8xNzY5MjA1OC81NDkyMzE1ODQtNjRmMTNiMzktZGEwNi00ZjU4LWFkZDAtY2ZjNDRmMDRkYjRlLnBuZz9YLUFtei1BbGdvcml0aG09QVdTNC1ITUFDLVNIQTI1NiZYLUFtei1DcmVkZW50aWFsPUFLSUFWQ09EWUxTQTUzUFFLNFpBJTJGMjAyNjEyMTIlMkZ1cy1lYXN0LTElMkZzMyUyRmF3czRfcmVxdWVzdCZYLUFtei1EYXRlPTIwMjYxMjEyVDA2NDM0OVomWC1BbXotRXhwaXJlcz0zMDAmWC1BbXotU2lnbmF0dXJlPTM3YjI0ZWUzYTZhZjg3MTcwNGU5MDQ1YTQzODMzNTU5NmVjN2FhNWM0NTFiNTA1MWQwMTIyZjExODg3Nzc3YTImWC1BbXotU2lnbmVkSGVhZGVycz1ob3N0JnJlc3BvbnNlLWNvbnRlbnQtdHlwZT1pbWFnZSUyRnBuZyJ9.Wj3wsL15u1l7G1aTJtxJMge0WM6058righxlN5nZZ1U)

[Docs](https://docs.dimensional.org) •
[Research](https://research.dimensional.org/) •
[Demos](https://demos.dimensional.org/archive) •
[Hardware](#hardware) •
[Installation](#installation) •
[Agent CLI & MCP](#agent-cli-and-mcp) •
[Blueprints](#blueprints) •
[dimTELE: Remote Teleop](#dimtele-remote-teleop) •
[Development](#development)

Dimensional is the open-source operating system for general robotics. We are a runtime, SDK, and operating system that natively supports robotics primitives like navigation, manipulation, perception, spatial memory, and agentic control across all types of hardware (humanoids, drones, manipulators, quadrupeds). With Dimensional, your agent can control robots by tool calling our primitives for classical use cases in real time while using a model (VLA, LLM, frontier robotics models, etc) for learned policies. Dimensional also offers teleoperation and data management tools as hosted services or locally to help developers collect data and train policies.

|
![]() |

![Agentive Manipulation](/dimensionalOS/dimos/raw/main/assets/readme/agentic_manipulation.gif)

![Agentive Manipulation](/dimensionalOS/dimos/raw/main/assets/readme/agentic_manipulation.gif)

[Watch video](https://x.com/stash_pomichter/status/2010471593806545367)[Watch video](https://x.com/stash_pomichter/status/2036244936027414711)![Agents](/dimensionalOS/dimos/raw/main/assets/readme/agentic_control.gif)

![Agents](/dimensionalOS/dimos/raw/main/assets/readme/agentic_control.gif)

![Spatial Memory](/dimensionalOS/dimos/raw/main/assets/readme/spatial_memory.gif)

![Spatial Memory](/dimensionalOS/dimos/raw/main/assets/readme/spatial_memory.gif)

[Watch video](https://x.com/stash_pomichter/status/2015912688854200322)[Watch video](https://x.com/stash_pomichter/status/1980741077205414328)![Drone Swarm](/dimensionalOS/dimos/raw/main/assets/readme/drone_swarm.gif)

![Drone Swarm](/dimensionalOS/dimos/raw/main/assets/readme/drone_swarm.gif)

![Perception](/dimensionalOS/dimos/raw/main/assets/readme/perception.png)

![Perception](/dimensionalOS/dimos/raw/main/assets/readme/perception.png)

[Watch video](https://x.com/stash_pomichter/status/2064831743195295759)Quadrupeds |
|

[·](/dimensionalOS/dimos/blob/main/dimos/robot/deeprobotics/m20/deploy/README.md)

Deep Robotics Lynx M20


Boston Dynamics Spot

**Humanoids**[·](/dimensionalOS/dimos/blob/main/docs/platforms/humanoid/g1/index.md)

Unitree G1

Galaxea R1 Pro**Arms**[·](/dimensionalOS/dimos/blob/main/docs/capabilities/manipulation/index.md)

UFactory xArm 6/7, Lite6[·](/dimensionalOS/dimos/blob/main/docs/capabilities/manipulation/piper_integration.md)

AgileX Piper[·](/dimensionalOS/dimos/blob/main/docs/capabilities/manipulation/openyam_integration.md)

OpenYAM

OpenArm[·](/dimensionalOS/dimos/blob/main/docs/capabilities/manipulation/a1z.md)

Galaxea A1Z[·](/dimensionalOS/dimos/blob/main/docs/capabilities/manipulation/makermods_metal_integration.md)

MakerMods Metal[·](/dimensionalOS/dimos/blob/main/docs/capabilities/manipulation/seeed_b601_dm_integration.md)

Seeed reBot B601-DM

A-750**Drones**

DJI (via RosettaDrone / MAVLink)**Sensors & teleop**[·](/dimensionalOS/dimos/blob/main/dimos/hardware/sensors/lidar/livox)

Livox Mid-360[·](/dimensionalOS/dimos/blob/main/dimos/hardware/sensors/camera/realsense/README.md)

Intel RealSense[·](/dimensionalOS/dimos/blob/main/dimos/teleop/README.md)

Meta Quest / PICO

Force Torque SensorPaste this into Claude Code, Cursor or Codex. It installs DimOS and plays back a recorded robot session.

```
Install DimOS from https://github.com/dimensionalOS/dimos and run the Go2 replay demo.
```


Use the official installer to set up system dependencies, Python, and dimOS:

`curl -fsSL https://raw.githubusercontent.com/dimensionalOS/dimos/main/scripts/install.sh | bash`

See

[for non-interactive and advanced options.]`scripts/install.sh --help`


See [installer options](/dimensionalOS/dimos/blob/main/docs/installation/index.md), or platform notes:

Full system requirements, tested configs, and dependency tiers:

[docs/requirements.md]

If you need to install without the script, follow the system-package and Python steps for [Ubuntu](/dimensionalOS/dimos/blob/main/docs/installation/ubuntu.md#manual-installation), [macOS](/dimensionalOS/dimos/blob/main/docs/installation/osx.md#manual-installation), or [Nix](/dimensionalOS/dimos/blob/main/docs/installation/nix.md#manual-installation).

Activate the environment using the command printed by the installer, then run:

```
# Replay a recorded quadruped session (no hardware needed)
# NOTE: First run will show a black rerun window while ~75 MB downloads from LFS
dimos --replay run unitree-go2
```

```
# The installer's default extras include simulation support.
# Run quadruped in MuJoCo simulation
dimos --simulation run unitree-go2
# Run humanoid in simulation
dimos --simulation run unitree-g1
```

```
# Control a real robot (Unitree quadruped over WebRTC)
export ROBOT_IP=<YOUR_ROBOT_IP>
dimos run unitree-go2
```

| Run command | What it does |
|---|---|
`dimos --replay run unitree-go2` |
Quadruped navigation replay — SLAM, costmap, A* planning |
`dimos --replay --replay-db go2_bigoffice run unitree-go2-memory` |
Quadruped temporal memory replay |
`dimos --simulation run unitree-go2-agentic` |
Quadruped agentic + MCP server in simulation |
`dimos --simulation run unitree-g1` |
Humanoid in MuJoCo simulation |
`dimos --replay run drone-basic` |
Drone video + telemetry replay (requires `dimos[drone]` extra) |
`dimos --replay run drone-agentic` |
Drone + LLM agent with flight skills (replay, requires `dimos[drone]` extra) |
`dimos run demo-camera` |
Webcam demo — no hardware needed |
`dimos run keyboard-teleop-xarm7` |
Keyboard teleop with mock xArm7 (requires `dimos[manipulation]` extra) |
`dimos --simulation run unitree-go2-agentic-ollama` |
Quadruped agentic with local LLM (requires
`ollama serve` ) |

Drone replay needs the `drone`

extra even without hardware. If it is missing, run `uv pip install 'dimos[drone]'`

in your active environment.

Full blueprint docs:

[docs/usage/blueprints.md]

The `dimos`

CLI manages the full lifecycle — run blueprints, inspect state, interact with agents, and call skills via MCP.

```
dimos run unitree-go2-agentic --daemon # Start in background
dimos status # Check what's running
dimos log -f # Follow logs
dimos agent-send "explore the room" # Send agent a command
dimos mcp list-tools # List available MCP skills
dimos mcp call move_to --arg x=0.5 --arg relative=true # Call a skill directly
dimos stop # Shut down
```

Full CLI reference:

[docs/usage/cli.md]Connect a coding agent (Claude Code, Codex, Cursor, …):

[dimos/agents/mcp/README.md]

**dimTELE** is hosted teleoperation for DimOS robots: operate them remotely from any browser or Quest headset over WebRTC. The robot dials out to a hosted broker, so you don't need to open any inbound ports on the robot's network. It works behind a home router, on Wi-Fi, wired LAN, or cellular.

-
Open the

[Dimensional console](https://console.dimensional.org/console/keys), sign in, and create an API key (**API keys → Create key**). -
Run a teleop blueprint on the robot, passing the key as

`TRANSPORTS__BROKER__API_KEY`

:# Robot dials out to the broker with your API key TRANSPORTS__BROKER__API_KEY=<your-api-key> \ dimos run teleop-hosted-go2-transport

-
Your robot appears under

**Available Robots**— click**Connect**and drive the robot from the browser.

| Blueprint | Notes |
|---|---|
`teleop-hosted-go2-transport` |
Browser teleop — drive + camera + minimap + click-to-nav (recommended) |
`teleop-hosted-go2-multicam` |
Adds a second RealSense, operator-selectable, mux'd into one video track |

Full guide:

[dimTELE]•[WebRTC internals]

See below a simple robot connection module that sends streams of continuous `cmd_vel`

to the robot and receives `color_image`

to a simple `Listener`

module. DimOS Modules are subsystems on a robot that communicate with other modules using standardized messages.

```
import threading, time, numpy as np
from dimos.core.coordination.blueprints import autoconnect
from dimos.core.coordination.module_coordinator import ModuleCoordinator
from dimos.core.core import rpc
from dimos.core.module import Module
from dimos.core.stream import In, Out
from dimos.msgs.geometry_msgs.Twist import Twist
from dimos.msgs.sensor_msgs.Image import Image, ImageFormat
class RobotConnection(Module):
cmd_vel: In[Twist]
color_image: Out[Image]
@rpc
def start(self):
threading.Thread(target=self._image_loop, daemon=True).start()
def _image_loop(self):
while True:
img = Image.from_numpy(
np.zeros((120, 160, 3), np.uint8),
format=ImageFormat.RGB,
frame_id="camera_optical",
)
self.color_image.publish(img)
time.sleep(0.2)
class Listener(Module):
color_image: In[Image]
@rpc
def start(self):
self.color_image.subscribe(lambda img: print(f"image {img.width}x{img.height}"))
if __name__ == "__main__":
ModuleCoordinator.build(
autoconnect(
RobotConnection.blueprint(),
Listener.blueprint(),
)
).loop()
```

Blueprints are instructions for how to construct and wire modules. We compose them with
`autoconnect(...)`

, which returns a `MetaBlueprint`

. Call `.solidify()`

to resolve
choices into a concrete `Blueprint`

; streams connect by `(name, type)`

.

Blueprints can be composed, remapped, and have transports overridden if `autoconnect()`

fails due to conflicting variable names or `In[]`

and `Out[]`

message types.

A blueprint example that connects the image stream from a robot to an MCP-backed LLM agent for reasoning and action execution.

```
from dimos.core.coordination.blueprints import autoconnect
from dimos.core.coordination.module_coordinator import ModuleCoordinator
from dimos.core.transport_factory import make_transport
from dimos.msgs.sensor_msgs.Image import Image
from dimos.robot.unitree.go2.connection import GO2Connection
from dimos.agents.agent import Agent
from dimos.agents.mcp.mcp_server import McpServer
from dimos.agents.skills.observe_skill import ObserveSkill
blueprint = autoconnect(
GO2Connection.blueprint(),
ObserveSkill.blueprint(),
McpServer.blueprint(),
Agent.blueprint(),
).transports({("color_image", Image): make_transport("go2/color_image", Image)})
# Run the blueprint
if __name__ == "__main__":
ModuleCoordinator.build(blueprint).loop()
```

[Modules](/dimensionalOS/dimos/blob/main/docs/usage/modules.md)[LCM](/dimensionalOS/dimos/blob/main/docs/usage/lcm.md)[Blueprints](/dimensionalOS/dimos/blob/main/docs/usage/blueprints.md)[Transports](/dimensionalOS/dimos/blob/main/docs/usage/transports/index.md)— Zenoh, LCM, DDS, ROS 2[Data Streams](/dimensionalOS/dimos/blob/main/docs/usage/data_streams/index.md)[Configuration](/dimensionalOS/dimos/blob/main/docs/usage/configuration.md)[Visualization](/dimensionalOS/dimos/blob/main/docs/usage/visualization.md)[Web](/dimensionalOS/dimos/blob/main/docs/web/index.md): cockpit, web SDK, relay

```
export GIT_LFS_SKIP_SMUDGE=1
git clone https://github.com/dimensionalOS/dimos.git
cd dimos
# Run the default test suite (uv run syncs deps on demand; --all-groups
# only needed for self-hosted tests / mypy — see docs/development/testing.md)
uv run pytest --numprocesses=auto dimos
```

Python is our glue and prototyping language, but we support many languages via LCM interop.

Source: https://github.com/dimensionalOS/dimos
