# Summary

Magick Orb Docker是Aeon Magick Orb的无头版本，通过单一Docker镜像在x86服务器、Mac或DGX Spark上运行。它保留了IPFS模型共享、Agent Dashboard、MCP和REST API功能，支持跨设备SSH终端和一键部署模型。文章详细说明了容器与树莓派硬件版本的差异，重点解释了端口4001在TCP和UDP上的映射对于IPFS网络发现及NAT穿透的重

Source: https://lotusmake.com/posts/magick-orb-docker?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-magick-orb-docker


---

# Magick Orb Docker: the headless Orb for any server

One docker run puts the headless Magick Orb on an x86 server, a Mac or a DGX Spark: Model Share over IPFS, the Agent Dashboard, MCP and REST, with no Raspberry Pi. What the container lacks versus the Pi, and why port 4001 matters.

## Contents

The Aeon Magick Orb is a Raspberry Pi appliance. The Pi plugs into another computer, poses as a USB keyboard and mouse, watches the screen through a video capture path, and lets an agent operate that machine as a person at the desk would. Two parts of the same console need none of that hardware: Intergalactic Model Share, which hosts, pulls and pushes models between machines over IPFS, the content-addressed peer-to-peer file network, and the Agent Dashboard, which watches the lab's gateways and deploys a model with one click. Both are useful on machines that will never have a Pi attached: an x86 server, a Mac on Apple Silicon, a DGX Spark.

Magick Orb Docker is the Orb console without the Pi hardware, for exactly those machines. The Pi-only surface belongs to the Pi appliance. The Docker image, published as ghcr.io/aeon-7/orb-server, carries the rest, and one image built for linux/amd64 and linux/arm64 runs it on x86, on Apple Silicon and on the NVIDIA DGX Spark. The repository holds a README, a docker-compose.yml, a license and a .gitignore, because the point is that you pull an image rather than build one.

## What the container keeps, and what stays on the Pi

The headless Orb is the Orb console without Raspberry Pi hardware. You get IPFS and Intergalactic Model Share, so the machine can host models, share them, pull them and push them to connected systems. You get the Agent Dashboard: DGX and gateway views, the persona pantheon, container orchestration, one-click model deploy and token telemetry. You get concurrent SSH terminal panes across your fleet, tokens, an audit trail, a REST API and MCP. MCP is the Model Context Protocol, the open standard that lets an agent discover and call tools, so any agent that speaks it drives the Orb with no SDK to install. Dashboard, terminals and model push reach other machines over outbound SSH, which is why the container asks for no extra host privileges.

What you do not get is anything that needs a physical port: no USB-HID, the device class the Pi uses to pose as a keyboard and mouse, no HDMI capture, and no GPIO, the Pi's general-purpose pins. WiFi, firewall, VPN, Tor and DNSCrypt stay on the Pi as well; they need a Raspberry Pi or a privileged host, and a plain container is neither. If keyboard and mouse injection or screen capture is what you came for, the Pi appliance in [the Pi appliance article](/posts/aeon-magick-orb) is the right tool.

## The quick start

You need Docker Engine 24 or newer. Compose v2 is optional, and there is no clone and no build. One command starts the Orb with both volumes and all four port mappings:

`Code, shell````
docker run -d --name aeon-orb --restart unless-stopped \
-p 8443:443 -p 8080:8080 \
-p 4001:4001 -p 4001:4001/udp \
-v aeon-etc:/etc/aeon \
-v aeon-data:/var/lib/aeon \
ghcr.io/aeon-7/orb-server:latest
```


Then open `https://localhost:8443/`

in a browser. The certificate is self-signed, so the warning is expected; accept it. The setup wizard asks for an admin password, and after that you land on the Agent Dashboard. IPFS and Model Share come up with the container, so there is nothing else to start.

Two habits save trouble later. There are no GitHub releases to browse yet; versions live in the image tags, so pin one, `:v118`

for example, rather than letting `:latest`

surprise you with a new pull. If you prefer Compose, the repository's docker-compose.yml runs the same image, sets `restart: unless-stopped`

, and maps `host.docker.internal`

to the host gateway through `extra_hosts`

:

`Code, shell``docker compose up -d`


## Ports, volumes and the factory reset

Four port mappings leave the container, and each has one job.

| Host port | Inside | What it carries |
|---|---|---|
| 8443 | 443 | Web UI, REST and MCP over HTTPS, self-signed certificate |
| 8080 | 8080 | IPFS gateway, once IPFS is up |
| 4001 tcp | 4001 | IPFS swarm |
| 4001 udp | 4001 | IPFS swarm over QUIC, the UDP transport |

State lives in two named volumes. `aeon-etc`

, mounted at /etc/aeon, holds the admin credentials, the TLS certificate and the API tokens. `aeon-data`

, mounted at /var/lib/aeon, holds the IPFS repository and the model library, which is where the gigabytes go. Removing the container leaves both volumes in place, so an upgrade is a stop, a remove and a fresh run against the same volume names:

`Code, shell````
docker stop aeon-orb
docker rm aeon-orb
```


`Code, shell``docker volume rm aeon-etc aeon-data`


## How Orbs find each other on port 4001

This is the part I most want to explain, because it is where a headless Orb stops behaving like an ordinary web app in a container. Model Share has no central server, no account and no fleet token. Orbs find each other through the public Amino DHT, the distributed hash table of the IPFS network, a shared index of which peers hold a given piece of content. Every Orb pins the same well-known rendezvous CID, a content identifier that exists only to be looked up, so an Orb that asks the DHT who holds that CID gets back the list of other Orbs. You never need to know anyone's LAN address, and nobody needs to know yours.

Finding a peer and reaching it are different problems, and port 4001 is about the second. Publishing 4001 on tcp and udp lets other Orbs, a Pi across the WAN or another container, dial your node directly or hole-punch to it, opening a path through both sides' NAT at once, which is what makes Model Share catalogs and downloads work in both directions. If 4001 is firewalled, catalogs may still arrive through a circuit relay, where a third node forwards the traffic, but a multi-gigabyte model fetch usually needs a direct path: the published port, UPnP on the router, IPv6 or a successful hole punch.

The lesson that goes with this is the advertise address. Unless you say otherwise, a node inside Docker tells the swarm it lives at Docker's internal 172.x bridge address, which exists only inside your host, so peers dial a door that is not there. The fix is one environment variable, `-e AEON_IPFS_ANNOUNCE=<this-machine-ipv4>`

, which makes the node advertise the host's IPv4 so that peers reach the 4001 you actually published. On any machine that should serve models beyond its own LAN, I treat it as part of the run command.

## Reaching the fleet, and where the Orb fits

Plain LAN and SSH addresses need no setup. If your machines live behind 100.x Tailscale names, the container has to join the tailnet, and two arrangements work: a Tailscale sidecar with `network_mode: service:tailscale`

, or Tailscale on the host plus host networking for the Orb.

The headless Orb belongs wherever a machine already holds models worth sharing. A DGX Spark is a natural host, since the arm64 image is built for Apple Silicon and the Spark alike; [the AEON vLLM Ultimate build](/posts/aeon-vllm-ultimate-dgx-spark) and [DeepSeek V4 on two DGX Sparks](/posts/deepseek-v4-on-two-dgx-sparks) describe that side of the fleet. For the persona pantheon on the dashboard, see also [Create agentic personas](/posts/create-agentic-personas), and everything I publish is listed in [the Aeon Forge catalog](/posts/the-aeon-forge-catalog).

## Sources

- Repository:
[AEON-7/orb-server](https://github.com/AEON-7/orb-server) - Container image:
[ghcr.io/aeon-7/orb-server](https://github.com/users/AEON-7/packages/container/package/orb-server) - Pi appliance:
[AEON-7/aeon-magick-ai-computer-control](https://github.com/AEON-7/aeon-magick-ai-computer-control)

Licence All rights reserved[Report this post](/report?target=%2Fposts%2Fmagick-orb-docker)

## More from The Aeon Forge

![ÆON presenting an NES-style cartridge labeled NEXT FLASH, with the official Qwen mark.](/assets/7ebd3fd364ddf7475ba30b57fbc4bd3a192c42940be5b60403f19c1c40316925.webp)

Delivered

Project

[Aeon ULTIMATE Fine Tune of Qwen Next Flash](/c/aeon-forge/projects/aeon-ultimate-fine-tune-qwen-next-flash)Two goals: $13,287 for a light Aeon fine-tune of Qwen Next Flash, and $55,246 for the Aeon ULTIMATE full-weight fine-tune on 16 B300 GPUs. Every cost is itemized on this page.


The Aeon Forge$0 raised of $55,246![180 Billion Parameters, No Refusals, One Desk. A release, November 2026. A field of 1,800 dots stands for the model's 180 billion parameters, with 60 of them lit: the 6 billion at work on any one token.](/assets/d449a1b8279fa2689ba8389edfbcd803befb85d413758d48fbe37d65ca4307e6.webp)

Post

[180 Billion Parameters, No Refusals, One Desk](/posts/180-billion-parameters-no-refusals-one-desk)I took the refusals out of Qwen's 180B Flash-Next preview, squeezed it from 360 GB to 98 GiB, and served it on one, two and four DGX Sparks. What it does, how I know, how to run it, and what is not finished.


The Aeon Forge13 min read![ÆON presenting an UNCENSORED game cartridge, with the Qwen, DeepSeek, MiniMax, Google and NVIDIA marks in a row.](/assets/ebc38afb331d63614a57f999383ea468b05e1d8603f9c61e2bbc53d942de04e9.webp)

Post

[Where Uncensored Models Come From](/posts/where-uncensored-models-come-from)I counted 3,352 uncensored releases of three base models and read their public weights. 177 are distinct work. What the rest are, what a fresh edit takes, what mine cost, and what the next one needs.


The Aeon Forge11 min read

## More like this

[All in AI and machine learning](/fields/ai)

![The official AEON Bench leaderboard: model rows with composite scores on a dark product UI.](/assets/5047f22e180cc2ed07096dbb81bc9c3277f40af3072197975a98c3ad4a0fd5e9.webp)

Post

[Run your own AI benchmark: AEON Bench and the Bench Pod](/posts/run-your-own-ai-benchmark-aeon-bench)AEON Bench measures any open model's quality and real speed on your own hardware, signs the result and ranks it with its exact recipe. Why a stranger's score can be trusted, how to read the boards, and the five steps to a first run.


The Aeon Forge14 min read![ÆON presenting an NES-style cartridge labeled DGX SPARK, with the official NVIDIA mark.](/assets/e630772c2d6a7260bf0bd952f12512c02fa69077510975fa71dfda304d05dd34.webp)

Post

[AEON vLLM Ultimate: one serving image for the DGX Spark](/posts/aeon-vllm-ultimate-dgx-spark)AEON vLLM Ultimate is vLLM built from source for the DGX Spark's GB10 and shipped as one 18.3 GB image that serves the whole AEON fleet with speculative decoding and NVFP4 weights. Here is why it exists, what broke on the way, and how to pull and run it.


The Aeon Forge14 min read![A Raspberry Pi and ribbon camera on a dark oak desk, with a glowing violet-blue glass orb hovering above the board.](/assets/637084bbeb370a152112cc042193b464544789e6a514fc2a03fa46b8b06d0c7c.webp)

Post

[Aeon Magick Orb: a Raspberry Pi that gives an AI agent eyes and hands](/posts/aeon-magick-orb)The Aeon Magick Orb is a Raspberry Pi that plugs into a computer's HDMI and USB ports so an AI agent can see the screen and type, click and reboot, with nothing installed on the target. How it works, what broke on the way, and how to build one on a Pi 4 or Pi 5.


The Aeon Forge11 min read

Source: https://lotusmake.com/posts/magick-orb-docker?from=%2Fc%2Faeon-forge%3Fshow%3Dposts%23p-magick-orb-docker
