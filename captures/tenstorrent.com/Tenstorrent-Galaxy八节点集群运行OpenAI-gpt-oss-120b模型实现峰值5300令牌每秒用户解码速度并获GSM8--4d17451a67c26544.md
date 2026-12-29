# Summary

Tenstorrent宣布其Galaxy系统运行OpenAI的gpt-oss-120b模型，在8台设备组成的集群中实现峰值5300令牌/秒/用户的解码速度，GSM8K数据集平均3000令牌/秒且得分95.8%。该部署利用MoE架构和Blackhole芯片，通过优化数据放置与管道复用，平衡了速度与成本，展示了从单台到数十台机器的可扩展性，适合低延迟推理场景。

Source: https://tenstorrent.com/newsroom/tenstorrents-galaxy-blackhole-gpt-oss-12


---

[Back](/newsroom)

# Galaxy reaches industry-leading 5,300 t/s/u decode speed on gpt-oss-120b

OpenAI's gpt-oss-120b running at up to 5,300 tokens/sec/user on eight Tenstorrent Galaxy systems. Across the full GSM8K dataset it averages 3,000 tokens/sec/user and scored 95.8%.

![](/_next/image?url=https%3A%2F%2Fcdn.sanity.io%2Fimages%2Fjpb4ed5r%2Fproduction%2F13afb1922eb1dda878151e091adbe81516ccee77-1620x1080.png&w=3840&q=75)

### The model and the hardware it runs on

gpt-oss-120b is an open-weight language model from OpenAI. It uses a Mixture-of-Experts (MoE) architecture, routing each token through just 4 of its 128 experts rather than activating the entire model. This allows it to use approximately 5.1 billion of its 117 billion parameters per token, improving computational efficiency.

Tenstorrent Galaxy packs 32 Blackhole chips into a single 6U server with 6.2 GB of on-chip SRAM and 1 TB of GDDR6 DRAM. Galaxy connects over standard Ethernet, allowing systems to scale from a single Galaxy to tens of machines.

Tenstorrent's architecture is built around efficient data placement and data movement. High-bandwidth on-chip SRAM keeps data close to compute, while GDDR6 provides the capacity for larger models. During token generation, moving model weights between memory and compute can become a major performance bottleneck. This project focuses on minimizing that bottleneck to accelerate inference and deliver tokens to users faster.

### How gpt-oss-120b runs on an eight-Galaxy cluster

Every layer is split across a 4×4 mesh of 16 Blackhole chips. Expert weights on the critical path are stored in on-chip SRAM in BF4, our block floating-point format, while the remaining weights are streamed from DRAM.

![](/_next/image?url=https%3A%2F%2Fcdn.sanity.io%2Fimages%2Fjpb4ed5r%2Fproduction%2F8e2505752fd1caeaf68cb96e264a9f7e092e79ab-1999x527.png&w=3840&q=75)

Next, the pipeline is recycled. Unlike wafer-scale designs that dedicate a pipeline stage to each layer, we reuse stages: the full weights live in DRAM, and each stage loads the next layer's weights into SRAM while it computes the current one. That gives us the per-user speed of a 24-Galaxy deployment on just 8.

Between stages, chips pass activations over direct, low-latency Ethernet links. The pipeline is laid out to follow the system's physical cabling. Together, these pieces make a system that scales: the same design runs on anything from a single Galaxy to tens of machines, so you can choose when to trade cost against performance.

### 5,300 tokens/sec/user at peak, 3,000 on average

GSM8K (Grade School Math 8K) is a set of about 8,500 grade-school math word problems from OpenAI. Each takes several steps of reasoning to reach a single numeric answer.

On the full GSM8K dataset, our deployment of eight Galaxy systems (256 Blackhole chips) averaged 3,000 tokens/sec/user and scored 95.8%, with speed peaking at up to 5,300 tokens/sec/user. These figures cover decode only, using GSM8K's short prompts, and don't include time to first token

Tenstorrent Galaxy runs gpt-oss-120b fast for each user, keeps the model accurate, and scales from one system to tens of machines. If you're planning inference capacity for low-latency workloads, [talk to our team](https://tenstorrent.com/contact/enterprise) about how Galaxy fits your deployment, or [explore Galaxy](https://tenstorrent.com/hardware/galaxy).


AnnouncementsNewsroom

![](/_next/image?url=https%3A%2F%2Fcdn.sanity.io%2Fimages%2Fjpb4ed5r%2Fproduction%2F3a574e666f250cd97831059ae4ca1d58703f9e42-1620x1080.png&w=3840&q=75)

Tenstorrent and ConfidentialMind Partner to Deliver Sovereign AI on Open Hardware

Nov 16, 2026


AnnouncementsOpen SourceNewsroom

![](/_next/image?url=https%3A%2F%2Fcdn.sanity.io%2Fimages%2Fjpb4ed5r%2Fproduction%2F251adb262ce009bda2cca47d9eb40ad822ce3a48-1620x1080.png&w=3840&q=75)

MiniMax M3.1 Flash, Now Live on Tenstorrent

Oct 22, 2026


AnnouncementsNewsroomArchitecture

![](/_next/image?url=https%3A%2F%2Fcdn.sanity.io%2Fimages%2Fjpb4ed5r%2Fproduction%2Fdd8ffbac46766857f15394e3e6d65b9f29ad4cfc-1620x1080.png&w=3840&q=75)

Tenstorrent Releases Open Source Beta of the Open Chiplet Atlas® (OCA) Harness

Oct 22, 2026

Source: https://tenstorrent.com/newsroom/tenstorrents-galaxy-blackhole-gpt-oss-12
