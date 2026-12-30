# @ZilanQian
**Zilan Qian**

Source: https://x.com/zilanqian/status/2096724355417829540?s=12

## Discussion reply chain

Main sections are ordered from oldest reply ancestor → submitted tweet. Quoted/retweeted reply chains are expanded inline where referenced, not globally re-sorted by timestamp.

### T1 @ZilanQian (Zilan Qian)

- ID: `2096724355417829540`
- URL: https://x.com/ZilanQian/status/2096724355417829540

Potentially robotic data collection in China. Feels not that different from data annotation one or two years ago, and potentially the same group of ppl (retired people and moms with young children). 

Now that data annotation doesn’t need them and start to recruit grad school and even PhD students. Will robotic data collection repeat the same story? 

It is ironic that humans end up realizing their values by feeding the machine which will one day renders them valueless.

> **Quoted reply chain (quote depth 1/20): @alacheng/2096533418725212504**
>
> #### Q1 @alacheng (头雁)
>
> - ID: `2096533418725212504`
> - URL: https://x.com/alacheng/status/2096533418725212504
>
> 看看机器人的智能咋来的，多少宝妈，老奶奶们在辛勤的劳作。据说这活每天都挺辛苦。现在是有多少智能就有多少含老人和宝妈量（这类小规模工作室在中国很多，切分散）
>
> [video](https://video.twimg.com/amplify_video/2096533336072314880/vid/avc1/720x1280/t0x2Jx04PDbaD6gj.mp4?tag=29)
>
>> **Quoted reply chain (quote depth 2/20): @alacheng/2096195872841425204**
>>
>> #### Q1 @alacheng (头雁)
>>
>> - ID: `2096195872841425204`
>> - URL: https://x.com/alacheng/status/2096195872841425204
>>
>> 机器人的数据都从哪里来呢？
>>
>> 互联网上视频数据：
>> 大量的互联网上的人类行动任务数据。这类数据规模庞大，但是噪音大，数据没有和机器人本体对齐，主要是应用于早期的预训练环节。
>>
>> 遥操类数据：
>> 人通过主臂，VR，动作捕捉手套等设备，实时控制真实的机器人本体进行数据采集。但数据采集成高高，只能适用于本体的机器人训练，他适合真机验证和后训练。
>>
>> 仿真环境数据：
>> simulation data：在虚拟的物理引擎中生成机器人训练的数据。这类数据优势是相对成本低，可规模化，适合于训练，策略验证和危险场景测试。这类代表企业向 @axisrobotics，主要是采用web3模式的众包物理AI数据引擎。他们主要是两种方式获取数据，一种是在浏览器中采用模拟操作机器人仿真器来获得机器人的技能行为数据， 一种是以用户为中心的移动应用程序，实现零门槛操作。该应用结合了最先进的实时手部姿态追踪技术，能够大规模地将人类视觉转化为机器人动作——涵盖日常活动和特定领域的各种工作流程，并支持从单部 iPhone 到多摄像头头带、腕式摄像头和 UMI 机械臂等模块化配置。
>>
>> UMI数据：
>> UMI （通用操作接口）类数据是人手持一个标准化的夹抓和摄像头，在真实世界中操作来采集数据。他的优势是保留爪子 + 摄影头等本体，而不需要一个完整的机器人，是人穿戴着这些设备进行数据生成。相对遥操类数据成本低，效率高。往往采用众包的方式来获取大量数据。他的效率是遥操类的5-10倍。
>>
>> EGO数据：
>> EGO（第一人称视角数据）类方式相比UMI又近一步，不需要爪子了，只需要采集者佩戴头戴式设备（如智能眼镜），以第一人称视角记录其在真实世界中完成任务的视频即可，低成本获取数据。
>>
>> 全模态技能采集类数据：
>> 同步记录视觉，听觉，触觉，身体姿态和运动轨迹尽量还原一项技能从环境感知动作执行到反馈调整的完成过程。但多模态采集下来的数据清洗难度仍然很高。
>>
>> 但这几种数据并非非此即彼。而是使用在不同阶段，EGO和UMI，仿真环境数据因为数据量较大放在了预训练阶段和中期训练阶段，而遥操类数据因为成本高但因为更贴近真机会在后训练阶段调整准确率中使用。当然不同公司使用的策略也不完全相同。
>>
>> ![image](https://pbs.twimg.com/media/HRcSpC7aMAA9SKf.jpg?name=orig)
>>
>>> **Quoted reply chain (quote depth 3/20): @alacheng/2092771339749007422**
>>>
>>> #### Q1 @alacheng (头雁)
>>>
>>> - ID: `2092771339749007422`
>>> - URL: https://x.com/alacheng/status/2092771339749007422
>>>
>>> 研究了一下（机器人）物理AI的数据赛道：
>>> 之前看过从openai出来一个工程师在深圳做的一家企业，主要是做物理AI 大脑的，他们目前主要是先通过开放的视频（或自己的封闭数据）先预训练出基本的机器人的基本技能。然后后续再根据真实环境下的机器人操作数据进行微调，甚至后面做RL学习。还有一类主要是在仿真器环境下进行学习，然后在迁移到真实环境下的数据进行近一步学习。而这里最核心的是就是需要有数据和产生数据的仿真器。有句话说得好，多少智能就需要多少数据。。。
>>>
>>> 而产生数据，现在市场上很多类型公司，有众包类，和工厂合作类，传统巨头（机器人和数据类巨头）以及结合众包的web3链上模式如： @axisrobotics 
>>>
>>> web3链上众包类：
>>> axisrobotics  @axisrobotics 是由 郡主Christine (✱,✱) @0xsexybanana创立的web3模式的众包物理AI数据引擎。他们主要是两种方式获取数据，一种是在浏览器中采用模拟操作机器人仿真器来获得机器人的技能行为数据，为了同时在不同场景下获得数据，仿真器他们采用google和英伟达开发的两种仿真器MuJoCo 和 IsaacSim，并且开发了自己的框架来整合到单一数据到模型管道中的跨模拟器框架。 一种是以用户为中心的移动应用程序，实现零门槛操作。该应用结合了最先进的实时手部姿态追踪技术，能够大规模地将人类视觉转化为机器人动作——涵盖日常活动和特定领域的各种工作流程，并支持从单部 iPhone 到多摄像头头带、腕式摄像头和 UMI 机械臂等模块化配置。最终输出结果为4D 手部姿态重建，并附带丰富的语言标注。https://docs.axisrobotics.ai/
>>>
>>> 工厂合作众包类：
>>> 其中工厂合作类代表是Praxis Robotics @praxisnation ，他的愿景是“让每家公司都变成数据供应商”，也就是他目前和上市公司和独角兽级企业集团紧密合作，服务遍及五大洲 6 万名员工，涵盖 150 多种环境类型。把工人日常的行为通过专有硬件进行收集。https://www.praxisrobotics.io
>>>
>>> 另一家则更多元模式，支持和工厂合作，也支持个人申请。http://tryasimov.ai 。如果工厂的员工从事体力劳动，他们希望收集这些数据。作为交换，将支付工厂员工的工资。对于规模更大的合作，并支持提供数据销售收益分成。
>>>
>>> http://hub.xyz 也是这类的代表，涵盖100 多个行业。需要经过网络上的申请，每家店铺都经过验证、签订合同并做好了数据采集准备，将大量的实体工作转化为培训机器人的数据。参与采集数据的中小企业后续将获得数据销售后分成https://hub.xyz/
>>>
>>> Cortex AI 也是做了一个网络的物理AI Cortex Marketplace，支持个人和中小企业申请提供垂直行业和工种的行为数据，在这个平台上，真实的工作场所可以通过进行以自我为中心的机器人动作捕捉和机器人远程操控会话获得报酬。https://cortexrobot.ai/
>>>
>>> http://humanarchive.ai 采用多模态（头戴相机 + 触觉手套 + IMU 等）真实人类数据，主打印度 gig economy
>>>
>>> 拥有 100 多名全职团队成员，从 30 多个国家的家庭、酒店、餐厅、农业、制造业、建筑业和零售业的 10 万多名贡献者和 500 多个行业合作伙伴处收集大规模多模态视频和传感器数据。
>>>
>>> 这类企业还有好多如：http://senseirobotics.com，http://www.praxisrobotics.io，http://www.luel.ai，http://www.xdof.ai
>>>
>>> 国内JD，也在中国宿迁开始采用众包方式数据收集者机器人数据。JD计划动员超过 10 万名当地市民（尤其是全职妈妈）在做日常家务时佩戴轻便的 JoyEgoCam ，之前我x上写过介绍 https://x.com/alacheng/status/2058725838179463465
>>>
>>> 训练数据的硬件：
>>> http://robocap.io 则是提供一个360度摄像头的帽子，任意一个工种带上这个帽子可以采集工作时的360度的行为数据。这家目前看只销售这类硬件，没有数据众包市场。https://robocap.io/
>>>
>>> http://ropedia.com也是提供一个360度的头盔式采集硬件，但他是一家全栈的物理ai企业，提供数据服务，也提供硬件，并且自己训练模型。
>>>
>>> 传统的机器人和数据巨头（众包）：
>>> 机器人http://figure.ai公司，本身也提供了一个众包平台，通过手机app，已经下载了26w+，上传了1600万的视频，覆盖108个国家，他们为此支付了1500万美金的报酬，感兴趣申请的可以https://www.figure.ai/index-app。
>>>
>>> 数据巨头scale，显然也没放弃这个市场，他主要通过全球数据收集网络（自建），通过不同的硬件如双手机械臂，鳞片式安全带，硬件由 Scale 管理和运营的定制硬件来收集各类行业工作场景数据，包括家庭，商业和工业场景等。https://scale.com/physical-ai
>>>
>>> 数据行业在LLM时代，产生了像scale，Surge AI这类几百亿美金的公司，离钱最近，现金流最好，但看起来也是各种模式竞争激烈的领域。在物理ai时代数据价值仍然重要，各种模式百花齐放。
>>>
>>>> **Quoted reply chain (quote depth 4/20): @alacheng/2058725838179463465**
>>>>
>>>> #### Q1 @alacheng (头雁)
>>>>
>>>> - ID: `2058725838179463465`
>>>> - URL: https://x.com/alacheng/status/2058725838179463465
>>>>
>>>> JD在中国宿迁开始采用众包方式数据收集者机器人数据 
>>>>
>>>> 在江苏宿迁建立了中国首个具身 AI 数据收集社区  JD计划动员超过 10 万名当地市民（尤其是全职妈妈）在做日常家务时佩戴轻便的 JoyEgoCam。
>>>>
>>>> 从家里擦桌子、叠衣服，到采摘水果、工厂工作、物流和老年护理……覆盖超过 100 种现实生活场景。 
>>>>
>>>>  这些设备精确捕捉关键生物力学数据——如上肢轨迹、力分布和手眼协调，并将其反馈到京东的数据中心，用于训练机器人模型。  
>>>>
>>>> 参与者一边赚钱一边帮助收集真实世界数据。
>>>> 目标？两年内超过 1000 万小时，以解决机器人技术最大的问题——真实物理世界数据的严重短缺。 
>>>>
>>>> YC在这个领域也投了多家公司：
>>>> Asimov（YC W26），通过众包让普通人（家庭、商家）在日常真实场景中记录数据，来训练人形机器人
>>>> -数据采集方式：参与者佩戴轻便设备（支持智能手机 + 专有硬件，如头戴/手部 rig）记录第一人称（egocentric）视频，捕捉日常任务（如做饭、清洁、办公、跑腿等）的上肢动作、手眼协调、物体交互等。京东用JoyEgoCam动员宿迁市民（含全职妈妈）做家务/工厂活；Asimov则全球招募家庭和商家，让他们“边做日常边赚钱”。
>>>> -模式：招募付费，帮着劳务公司出人力成本费用，作为交换要替Asimov收集数据
>>>> 官网：https://tryasimov.ai/
>>>>
>>>> Cortex AI (YC F25)
>>>>
>>>> 构建 Cortex Marketplace，让真实工作场所（工厂、办公室等）付费参与，托管 egocentric 数据采集 和机器人 teleop 会话。参与者/场所边正常工作边赚钱，提供多样真实世界数据
>>>>
>>>> 数据类型：真实职场 egocentric 人类视频（含手/身体姿态、深度、子任务标签） + 机器人轨迹 + human-in-the-loop 恢复数据。
>>>> 官网：http://cortexrobot.ai
>>>>
>>>> Human Archive (YC W26) -多模态重度采集版
>>>>
>>>> 在家庭、餐厅、酒店、零售、工厂等真实环境部署自定义硬件（egocentric RGB、立体深度、触觉手套、IMU、体感相机等），招募贡献者网络（目标5万+人），每天可产出数千小时数据
>>>>
>>>> 数据类型：HA-Multi（最大手动劳动多模态数据集，含力分布、手部重建等） + HA-Ego，完整标注后卖给前沿机器人 lab
>>>> 官网：http://humanarchive.ai
>>>>
>>>> Sensei (YC S24) —— “Scale AI for Robotics” 版
>>>>
>>>> 付费操作员网络 + 低成本硬件（<300美元的传感器化外骨骼臂等），让普通人/承包商在家或多样环境中录制人类演示数据
>>>>
>>>> 官网：http://senseirobotics.com
>>>>
>>>>> **Quoted reply chain (quote depth 5/20): @CyberRobooo/2058551782046113807**
>>>>>
>>>>> #### Q1 @CyberRobooo (CyberRobo)
>>>>>
>>>>> - ID: `2058551782046113807`
>>>>> - URL: https://x.com/CyberRobooo/status/2058551782046113807
>>>>>
>>>>> China is entering an era in which everyone is a data collector
>>>>>
>>>>> http://JD.com launched China’s first Embodied AI Data Collection Community in Suqian,Jiangsu(the hometown of http://JD.com founder Liu Qiangdong)
>>>>>
>>>>> They plan to mobilize over 100,000 local citizens(especially stay-at-home moms )to wear a lightweight JoyEgoCam while doing daily chores. From wiping tables and folding clothes at home, to fruit picking, factory work, logistics, and elderly care… covering more than 100 real-life scenarios.
>>>>>
>>>>> These devices precisely capture key biomechanical data--such as upper-limb trajectories, force distribution, and hand-eye coordination,and feed it back to JD's data centers to train robotic models.
>>>>>
>>>>> OFC,Participants earn money while helping collect real-world data. The goal?Over 10 million hours in two years to solve robotics’ biggest problem--the severe shortage of authentic physical world data.
>>>>>
>>>>> Really interesting way to get everyday people involved in advancing AI humanoid robots.
>>>>>
>>>>> ![image](https://pbs.twimg.com/media/HJFx7WeaMAA-ZiZ.jpg?name=orig)
>>>>> ![image](https://pbs.twimg.com/media/HJFx7XBaIAASl5D.jpg?name=orig)
>>>>>
>>>>>> **Quoted reply chain (quote depth 6/20): @CyberRobooo/2033547268687798348**
>>>>>>
>>>>>> #### Q1 @CyberRobooo (CyberRobo)
>>>>>>
>>>>>> - ID: `2033547268687798348`
>>>>>> - URL: https://x.com/CyberRobooo/status/2033547268687798348
>>>>>>
>>>>>> http://JD.com to Build the World's Largest Data Collection Center
>>>>>>
>>>>>> JD is currently constructing an embodied AI data collection center, aiming to address the shortage of real-world data required for training robots.
>>>>>>
>>>>>> It plans to establish a comprehensive data pipeline:Collection → Annotation → Training → Validation
>>>>>>
>>>>>> Data Volume Targets:
>>>>>> > Year 1: 5 million hours of human-centric video footage
>>>>>> > Year 2: 10 million hours of general data + 1 million hours of robot-generated data
>>>>>>
>>>>>> The data will be collected jointly by employees and external contributors, covering everyday environments such as homes, retail stores, factories, and restaurants.
>>>>>>
>>>>>> Simply put, the initiative involves transforming real-life actions and scenarios into training data for robots.
>>>>>>
>>>>>> ![image](https://pbs.twimg.com/media/HDicdZMaYAAvRjY.jpg?name=orig)
>>>>>>
