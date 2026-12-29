# Summary

Samuel Cardillo展示其工作站监控界面，集成GPU、CPU、内存及磁盘状态，并由Nous Research Hermes驱动的智能编排器辅助决策。该界面通过认证全局开放，支持远程管理实验室，无需远程桌面工具。其硬件包括2张RTX 6000 Pro、1张5090及DGX Spark，计划扩展至4张6000 Pro。该投资已翻倍回报，未来将增设NAS存储模型权重。

Source: https://pbs.twimg.com/media/HL3EGx8bAAA86pe.jpg?name=orig


---

### @CardilloSamuel (Samuel Cardillo)

this is the interface that's continuously open somewhere on my pc. it has a summary of each GPUs of the workstation (+ dgx spark), the CPU and RAM load, overview of disk usage AND the most important, an orchestrator powered by @NousResearch hermes to help me out take decisions, make changes, ... when needed. 

the interface is served to the web globally but gathed through auth and allow me to keep an eye on the lab, and work on it, even when i am not in front of it, just by texting it, just like if i had an employee sitting in the lab 24/7 - no need of parsec,  teamviewer, ...

its fun to see the GPUs sometimes bursting in activities since i am serving models to both customers and friends - the dgx spark being the "prod".

![image](https://pbs.twimg.com/media/HL3EGx8bAAA86pe.jpg?name=orig)

---

### @djnmrjnvc (Dejan Marjanović)

@CardilloSamuel @NousResearch Do you have 3 GPUs in one machine or it's 2x RTX6K and others separate?

---

### @CardilloSamuel (Samuel Cardillo)

@djnmrjnvc @NousResearch 3 GPUs (2* 6000 pro, 1* 5090), soon to be 4 by removing the 5090 and putting 2 more 6000. https://x.com/CardilloSamuel/status/2070782277530140782

> **Samuel Cardillo** (@CardilloSamuel):
> while lot of people are now waking up to the needs of buying hardware, i had started ~6 months ago already, slowly building the machine currently powering my devs, experiments, ... 2* 6000 pro blackwell, a 5090, a dgx spark ,a 9995 WX threadripper and 1 TB of RAM DDR5 ECC. this is currently one of my asset which literally appreciated the most, i probably doubled my money since then - and also, through contracts i got, it paid itself back. 
>
> a dgx spark is there too. i am thinking of adding one more. and obviously, everything is safely kept alive with SRT 3000VA srt3000xli UPS from APC. 
>
> my next investment is probably going to be a NAS to store as much weights as i can. 
>
> but all of this was the 1st few steps. more important is coming. just stay tuned!
> [video](https://video.twimg.com/amplify_video/2070781342871412736/vid/avc1/576x1024/TmZu_K8buE5V63Jc.mp4?tag=28)

---

### @djnmrjnvc (Dejan Marjanović)

@CardilloSamuel @NousResearch Dope, RTFKT vibes and a way to go setup. I got too late into the game for this one but luckily got 2x RTX6K on time.
