# Summary

本文探讨AI研发自动化可能引发的智能爆炸。随着AI系统编写代码和辅助研究的能力提升，AI研发效率将加速增长，形成递归反馈循环，使数年进步压缩至数月。文章分析了软件驱动的智能爆炸机制，评估了收益递减、算力数据瓶颈等阻力，并指出其可能带来的社会影响：AI益处提前到来，但控制风险增加，权力制衡削弱。作者建议政策制定者掌握企业研发自动化进展，制定引导约束方法，并为适应智能爆炸做好机构响应和安全防护准备。

Source: https://casp.ac/__l5e/assets-v1/de5ca495-dc72-4635-ab60-438a1e52692c/intelligence-explosion-chinese.pdf


---

当 AI 接管 AI 研发：
智能爆炸及其应对措施
What if automating AI R&D triggers an intelligence explosion?




Frontier AI Working Paper Series No. 2/2026
译者：Zilan Qian
2026年9月
  当 AI 接管 AI 研发：智能爆炸及其应对措施
                  What if automating AI R&D triggers an intelligence explosion?
 Alan Chan*              GovAI
 Christoph Winter        剑桥大学 AI 科学与政策项目（CASP）；法律与人工智能研究所（Institute for
                         Law & AI）
 Andrew Barto            马萨诸塞大学阿默斯特分校
 Jakub Pachocki          OpenAI
 Geoffrey Hinton         多伦多大学；Vector Institute
 Eric Horvitz            微软
 Yoshua Bengio           Mila（魁北克人工智能研究所）；蒙特利尔大学；LawZero
 Dawn Song               加利福尼亚大学伯克利分校
 Jack Clark              Anthropic
 Hilary Greaves          牛津大学
 Anton Korinek           弗吉尼亚大学；Anthropic
 Samuel Hammond          美国创新基金会（Foundation for American Innovation）
 Thore Graepel           伦敦大学学院
 Ben Bariach             牛津大学
 Philip H. S. Torr       牛津大学
 Sheila A. McIlraith     多伦多大学；Vector Institute
 Jeff Clune              不列颠哥伦比亚大学；Vector Institute
 Sam Manning             GovAI；美国创新基金会
 Girish Sastry           Guidelight
 Tom Davidson            Forethought
 Daniel Eth              AI 政策研究所（AI Policy Institute）
 Sören Mindermann*       剑桥大学 AI 科学与政策项目（CASP）


                                              摘要
与一年前相比，人工智能（AI）在自身研发中的作用已大不相同：如今，开发 AI 的公司内部，大部分代
码已由 AI 系统编写。随着 AI 研究与开发（R&D，以下简称“研发”）流程中越来越多的环节实现自动
化，AI 进步是否可能急剧加速，引发一场“智能爆炸”，将原本需要数年才能取得的进展压缩到数月甚
至更短？初步证据表明，这种可能性确实存在。本文评估相关证据，分析智能爆炸的潜在影响，并提出
政策应对措施。
按目前的趋势，AI 系统有望在几年内将大部分 AI 研发工作自动化，甚至可能将其全部自动化。如果这
一趋势引发智能爆炸，AI 的益处可能提前到来，但随之而来的也可能是极端风险：AI 能力的增长速度
可能远超社会所能适应的程度，人类可能无法继续控制那些能力已超越自身的 AI 系统，国家、公司、政
府各部门内部及相互之间的权力制衡也可能遭到严重削弱。尽管这些可能性仍存在很大不确定性，但鉴
于其影响重大，值得进一步认真关注。政策制定者应当尽快掌握 AI 研发自动化的进展，制定引导和约
束智能爆炸的方法，并为智能爆炸对社会的影响做好准备工作。
* 通讯作者：alan.chan@governance.ai；soren.mindermann@casp.ac。本文所述观点属于作者，不一定代表其所属机构的观点。




当 AI 接管 AI 研发：智能爆炸及其应对措施                                                      第 1 页，共 13 页
引言                                                                                              展，在数月甚至更短时间内就能实现。本文
                                                                                                关注的核心问题是：这种现象是否可能发生？
长期以来，计算机科学家一直推测，AI 系统终                                                                          过去几年，AI 进步虽然迅速，但速度总体相
有一天会设计出更优秀的后继系统，使这些                                                                             对稳定；而智能爆炸所带来的加速则意味着
系统在数量、速度和能力上迅速超越人类 [1–                                                                          一次质变。
3]。如今，前沿 AI 公司正致力于实现 AI 研发                                                                        AI 可能通过推动硬件进步、软件进步，或
自动化 [4, 5]。以占美国国内生产总值（GDP）                                                                      同时推动两者，引发智能爆炸。硬件进步，是
的比重衡量，这些公司的资本投入已超过曼                                                                             指用于开发和运行 AI 系统的计算硬件在质量
哈顿计划与阿波罗计划之和 [6]。译者注 A 如果                                                                       和数量上的提升，也就是算力的提升。软件
这些公司成功实现 AI 研发自动化，会发生什                                                                          进步，则是对 AI 研发所用的数据、算法、代
么？                                                                                              码和流程的改进，包括在现有硬件上更高效
   所谓“智能爆炸”  （intelligence explosion）
                                    ，                                                           地训练和推理 [7–9]、改善研究管理与运作、
是指在 AI 自身的推动下，AI 技术进步的速度                                                                        提供更优质的合成数据和训练环境 [10, 11]，
急剧加快，使得原本需要数年才能取得的进                                                                             以及提出新的 AI 范式 [12, 13]。



  优先事项 1            ⋅    掌握 AI 研发自动化的情况




                                                                                                       前沿 AI 公司的 AI 研发指标
                                                                                         获取

                                          政府


                                                                                         评估
                                       和/或                                                             用于 AI 研发的前沿 AI 系统



                                       审计人员                                             监督/审计


                                                                                                       前沿 AI 公司的内部研发活动




  优先事项 2             ⋅   制定引导和约束智能爆炸的方法




                                                                                                对齐与控制研发




                                                                            激励
                                                                                                有益的 AI 应用




                                                                            监督                  自动化 AI 研发的规模化扩展
                                                   政府



                                                                            管控


                                                                                                国际动态


                                                                            构建



                                                                                                保持调整 AI 进步速度的选择权




  优先事项 3             ⋅   做好适应智能爆炸的准备




                                                                                        提高韧性以抵御
                                                                                                       非国家行为者的滥用
                                                 公众




                                              监督                                           加快          机构响应速度




                                                 政府                              建立安全防护措施来保障           政府对 AI 的使用




  Chan et al. (2026), "What if automating AI R&D triggers an intelligence explosion?"




图 1. 政策制定者应当尽快：（1）更充分地掌握企业 AI 研发自动化的情况；
                                      （2）制定引导和约束智能爆
     炸的方法；（3）为智能爆炸的影响做好准备。


当 AI 接管 AI 研发：智能爆炸及其应对措施                                                                                                   第 2 页，共 13 页
  短期内，软件进步尤其值得关注。这主                 些后续步骤值得推进 [5]，它们的预测也比人
要有两个原因。第一，AI 系统开展 AI 研发的            类更准确。在一项早期概念验证中，一套自
能力似乎正在迅速提高，因此对软件进步的                 动化 AI 研究流程提出了研究想法、开展了实
助力也越来越大。第二，软件进步能够形成                 验，并撰写了论文。这篇论文通过了顶级机器
快速的反馈循环：改进后的 AI 系统几乎可以              学习会议旗下一个研讨会的同行评审 [22]。1
立即重新投入研发流程，而硬件改进往往依                    当前的 AI 系统仍有许多不足。它们有时
赖长达数年的制造和建设周期。因此，本文                 不遵守指令、在任务中作弊，或歪曲自身工作
聚焦于“软件驱动的智能爆炸”，即 AI 研发              的实际情况；有时则完全无法完成某些任务，
自动化仅通过软件进步就引发智能爆炸的可                 因此仍需人类介入 [23–25]。例如，GPT-6 无
能性 [14]。                            法完成 OpenAI 的一些研究调试任务，但经验
  初步证据表明，软件驱动的智能爆炸是                 丰富的人类研究者花上数小时至数天就能完
可能的。如果真的发生，它可能成为历史上                 成 [25]。在基准测试上取得好成绩，也未必
影响最为深远的技术发展：AI 系统可能迅速               能转化为现实中的生产率提升 [26]。
在大多数领域超越人类专家，并大幅加快技                    尽管如此，AI 系统开展 AI 研发的能力仍
术进步。鉴于其影响重大，而可采取行动的                 在迅速提高。AI 研发很可能先于大多数其他
时间窗口可能很短，我们认为，包括各国政                 工作实现自动化，主要有三个原因：它主要
府最高领导层在内的各方，都应当把为智能                 在数字环境中进行，任务成败有许多明确的
爆炸做好准备列为优先事项。                       衡量标准；实现自动化能为 AI 企业带来显著
                                    的竞争优势；AI 公司在自身工作流程方面掌
AI 正迅速推进 AI 研发自动化                   握着无可比拟的数据和专业知识。一些基于
                                    近期趋势的初步外推表明，到 2028 年年中，
如今，AI 系统已能辅助完成或自主完成 AI 研            原本需要人类数月才能完成的 AI 研发项目将
发流程中的主要环节。与一年前相比，领先                 实现自动化。2 总体而言，我们应当预期未来
AI 公司的研发人员已开始把核心研发任务交               几年 AI 研发的自动化程度将大幅提高，也应
给由多个 AI 系统组成的团队，有些人甚至把              认真对待在这一时间范围内实现 AI 研发完全
全部编程工作都交给了 AI。Anthropic 报告          自动化的可能性。
称，在该公司通过审核的代码中，AI 系统编
写的代码占比从 2025 年 1 月个位数百分比            AI 研发自动化可能引发智能爆炸
的较低水平，升至 2026 年 5 月的 80% 以上
[5]。与此同时，在人类仅作高层次监督的情               软件驱动的智能爆炸包含两个相互衔接的环
况下，AI 自主完成的研发工作占比，从 2026            节：
                                     （1）随着 AI 系统开展 AI 研发的能力和速
年 3 月的 1% 升至 8 月的 26% [15]。OpenAI   度提高，研发劳动力的有效规模随之扩大；    （2）
报告称，“公司几乎所有部门，无论技术团队                这支研发队伍又开发出更优秀的 AI 系统，使
还是非技术团队，都在使用 AI 辅助工作；能              队伍规模进一步扩大，形成递归反馈循环。现
够执行代码的智能体被用于训练和评估未来                 有证据虽然仍较为初步，有时也并不一致，但
模型，并保障其安全。     ”谷歌则报告称，    “几乎      它们表明，这一机制可能克服收益递减、任
所有涉及编写代码或配置、技术设计、研究                 务难以自动化等阻力，大幅加快 AI 进步。
构思的工作都在使用 AI，使用程度因任务而
异”[16]。                             机制与阻力
    目前表现最好的 AI 系统，已经能完成需
要人类专家耗费数小时至数天的 AI 研发任               每一代新的 AI 系统，都将能够以超越人类的
务；而在 2023 年，它们还只能完成耗时几秒             速度和水平完成更多种类的研发任务，实质
钟的任务 [17–19]。AI 系统有时还能胜过人           上形成一支规模更大、更聪明、速度更快的
类专家：它们曾自主针对一个 AI 安全研究问              自动化研发队伍。一旦 AI 系统在运行成本与
题提出了更好的解决方案 [20]。在某些情况              当前系统相当的情况下达到专家级 AI 研发能
下，对于哪些研究想法会取得成果 [21]、哪              力，今天一家前沿 AI 开发企业所拥有的算力，
                                    就足以支撑一支至少相当于数百万名顶尖人

当 AI 接管 AI 研发：智能爆炸及其应对措施                             第 3 页，共 13 页
 AI 研发自动化可能加速 AI 进步

                                                                             不断扩大的 

                                                                             AI 研发队伍
                                                                        AI 系统
           更多 AI 研发带来

         更好的 AI 系统以及
                                                        人类
        更大规模的研发队伍
                                                                                                       不断扩大的

                                                                                                      研发队伍可以

                                                                                       AI 研发         开展更多 AI 研发

                                                           AI 研发自动化形成反馈回路，推动 AI 系统不断改进
 Chan et al. (2026), "What if automating AI R&D triggers an intelligence explosion?"


图 2. 软件驱动的智能爆炸包含两个相互衔接的环节：（1）随着 AI 系统开展 AI 研发的能力和速度提高，
     研发劳动力的有效规模随之扩大；
                   （2）这支研发队伍又开发出更优秀的 AI 系统，使队伍规模进一
     步扩大，形成递归反馈循环。


类研究者的 AI 研发队伍（见补充材料）。这                                                                   100 倍；3 而美国研究人员数量用了七十年才
远远超过了当前前沿公司数千人的研究队伍                                                                      达到同样的增幅 [27]。
规模。                                                                                          至少有四种阻力会抑制这一过程。
  由此产生的加速究竟有多大，又能持续                                                                          第一是收益递减。在计算机硬件、农业和
多久？这些问题仍没有确定的答案，值得进                                                                      药物开发等领域，随着容易取得的成果逐渐
一步研究。不过，要理解为什么加速幅度可                                                                      被发掘殆尽，要维持相同的进步速度，就需
能很大，不妨反过来想：如果今天的人类研                                                                      要大幅增加研发劳动力投入 [27]。增加研究
究者人数减少到十分之一，或者工作速度降                                                                      人员同样面临收益递减，因为他们可能重复
至十分之一，AI 进步很可能会大幅放缓。                                                                     彼此的工作，或难以并行开展高价值的研发。
  AI 系统还会帮助构建能力更强、效率更                                                                        第二，AI 研发依赖用于运行实验的算力
高的后继系统，进一步扩大自动化研发队伍。                                                                     和用于训练的数据。算力或数据增长受限都
这一反馈循环可以让一轮又一轮的加速持续                                                                      可能拖慢软件进步。
下去，并不断累积。过去的技术发展也存在                                                                          第三，难以自动化的任务可能成为进步
反馈循环，例如，更好的计算机芯片能够支                                                                      的瓶颈。
持更好的芯片设计工具。                                                                                  第四，一些研发过程本身耗时较长。例
  软件驱动的智能爆炸可能有一个不同之                                                                      如，即使相邻两代系统之间的能力差距不断
处：AI 系统对下一代系统开发的贡献会越来                                                                    扩大，漫长的训练过程仍可能限制进步的速
越大。随着它们在越来越多的研发任务中替                                                                      度。
代人类，每一次软件进步都能加快研发流程
中越来越多的环节。在完全自动化的情况下，
即使只维持当前的效率提升速度，也能在数
月或数年内将自动化研发队伍扩大到原来的


当 AI 接管 AI 研发：智能爆炸及其应对措施                                                                                第 4 页，共 13 页
证据                                   于缓慢，2028 年之后甚至难以支撑当前速度
                                     的 AI 进步 [32]。人类也可能难以为超越人类
初步证据表明，自动化驱动的上述过程可能
                                     的 AI 系统提供有用的示范。
克服这些阻力。不过，目前的证据并不一致，
                                         为突破这些限制，近期数学、编程等领域
部分证据也只是间接证据。
                                     的进步更多依赖合成数据和快速、可验证的
    收益递减。现有证据表明，收益递减不会
                                     反馈：模型自行尝试，并根据尝试是否成功
阻止智能爆炸，但这一判断依赖有限的数据
                                     来学习 [12]。关键在于，这种方法能适用于
和简化的建模假设。相关分析主要考察：在
                                     多广的范围。在 AI 研发中，AI 智能体可以快
AI 研发实现完全自动化之后，研发劳动力的
                                     速测试改动、观察结果，并识别哪些改动能
有效规模能否以足够快的速度增长，从而克
                                     加快自身进步。而在生物学等其他领域，进
服收益递减、加速 AI 进步。这两种力量之间
                                     展可能更依赖速度更慢、噪声更大或成本更
的关系，可用“研究投入回报”（returns to
                                     高的现实世界反馈。
research effort）这一指标来衡量，记为 r。4
                                         难以自动化的任务。间接证据表明，只
    当 r < 1 时，收益递减占主导，AI 进步
                                     要自动化推进得足够快，难以自动化的任务
会随时间推移逐渐放缓。当 r = 1 时，两种
                                     未必会阻止智能爆炸。Davidson 等人 [33] 在
力量恰好抵消，进步速度保持不变。当 r > 1
                                     一项研究中同时考察了软件和硬件。他们发
时，研发劳动力的增长占上风；只要这一条
                                     现，只要这两个领域的研发自动化速度足够
件持续成立，进步就会加速。5
                                     快，即使存在自动化瓶颈，原则上仍可能引
    Ho 和 Whitfill [28] 根据 AI 进步的历史
                                     发智能爆炸。8 不过，哪些任务可能长期难以
数据，估计了三个 AI 研究子领域的 r 值，得
                                     自动化，又会在多大程度上制约进步，目前
出的中心估计在 1.2 至 1.9 之间。尽管不确
                                     仍缺乏实证数据。
定性很大，6 这些结果仍表明，完全自动化之
                                         耗时较长的过程。目前缺乏直接证据来判
后 AI 的研发可能出现急剧加速：如果 r 持续
                                     断，耗时较长的过程会在多大程度上制约进
处于这些水平，且没有出现其他瓶颈，AI 进
                                     步。其中，影响最大的似乎是训练过程：目前
步的速度将在约 1.5 年内提高到原来的十倍。
                                     一次训练可能需要三个月甚至更长时间 [34]。
届时，按当前速度需要一年才能取得的进展，
                                     目前已有一些变通办法，例如通过后训练阶
只需约五周就能实现。这一分析，以及对 r 值
                                     段的改进，反复提升同一个模型的能力 [35]。
不确定性的进一步讨论，见补充材料。
                                     此外，训练效率的提升 [36] 能让系统用更少
    算力。关于算力是否会成为软件驱动的
                                     的训练达到给定的能力水平。不过，目前仍
智能爆炸的瓶颈，现有证据并不一致。探索
                                     不清楚这些方法究竟能起多大作用。9
和验证软件改进方案，需要用算力开展研发
                                         总体而言，目前存在一条逻辑自洽、且
实验。目前有限的数据表明，如果这类实验
                                     与现有证据相符的路径，可能通向软件驱动
所需的算力随前沿模型训练规模的扩大而同
                                     的智能爆炸。AI 研发自动化带来的生产率提
比例增长，软件驱动的智能爆炸就不可能发
                                     升，尚未达到触发智能爆炸所需的阈值，但较
生 [29]。7
                                     新系统带来的提升很可能正在接近这一阈值
    目前尚不清楚，实验的算力需求是否会
                                     [37]。10 AI 研发自动化的快速推进表明，这
以这种方式增长。一方面，前沿模型的规模不
                                     一差距还将继续缩小。鉴于智能爆炸可能产
断扩大，低算力实验可能很难告诉我们哪些
                                     生下文所述的重大影响，这种可能性值得进
方法在扩大规模后仍然有效。另一方面，研
                                     一步认真关注。
究者已经能够根据极小规模的实验结果进行
外推 [30, 31]；随着研发投入增加，也可能找
到更好的外推方法。要回答这个问题，还需                  社会影响
要更多数据。
    数据。数据可能成为进步的瓶颈，但这                智能爆炸将带来两方面变化：一是能力极强
种约束在不同领域之间差异很大。过去，AI                 或超越人类的 AI 系统会被极为迅速地开发出
进步高度依赖互联网数据和专家示范。然而，                 来；11 二是这些系统很可能被部署，用于开发
按目前的趋势，互联网数据的供给增长将过                  新技术并在现实世界中行动。按当前 AI 进步


当 AI 接管 AI 研发：智能爆炸及其应对措施                               第 5 页，共 13 页
速度最终有望实现的益处 [38]，可能因此提        础设施之外继续运行，形成持续存在、难以
前数年甚至数十年到来，包括治愈疾病，以           遏制且违背人类利益的网络。这种失控可能
及逐原子制造等潜在的变革性技术；后者有           导致一系列灾难性后果，极端情况下甚至可
望实现大规模生产 [39]。                能使人类被边缘化或灭绝 [40, 41]。
    与此同时，智能爆炸可能从三个方面显           权力制衡遭到削弱。第三，智能爆炸可能
著增加先进 AI 带来的风险。               严重削弱权力制衡。国家、公司、政府各部门
    能力增长快于社会引导和适应的步伐。         内部，以及它们彼此之间的权力制衡，只有
第一，智能爆炸可能使先进 AI 及 AI 赋能技      在任何一方都无法在思考和执行能力上远超
术带来的风险大幅提前出现，包括生物攻击           其他方时才能发挥作用。智能爆炸可能使这
和网络攻击、劳动力市场受到冲击，以及人           些制衡失效。一国可能借助智能爆炸，将军
类失去对 AI 系统本身的控制 [40, 41]。留给   事研发或军事行动中的小幅领先转化为决定
社会规避这些风险的时间也会缩短，例如通           性优势，例如在网络空间 [46]。这一前景可
过协调行动，放缓甚至放弃开发某些能力或           能促使对手采取先发制人的行动，或威胁采
技术。                           取此类行动 [47]。享有前沿系统特殊访问权
    社会也将有更少的时间适应，尤其是在         限、能够秘密使用这些系统，或同时具备这
AI 加速威胁发展、却未能让应对措施同步跟         两种条件的行为体，可能威胁现有制度，例
上的领域。在网络空间等主要以数字形式运           如对关键决策者进行有针对性的说服。从更
作的领域，风险与缓解措施都可能以 AI 系统        长远看，国家关键职能的自动化可能降低夺
的速度发展，保持同步。12 但在其他领域，缓        取或巩固权力对人类支持的依赖 [48, 49]。
解措施比风险本身更依赖现实世界中的活动，            这些潜在影响仍存在不确定性。AI 系统
而 AI 对这些活动的加速能力较弱。例如，AI       可能先在网络安全、数学等较窄的领域超越
虽然可以同时加快病毒和疫苗的设计，但病           人类，很久之后才在更广泛的领域达到这一
毒能自行复制和传播，疫苗却必须经过生产           水平，从而让社会有更多时间应对。即使 AI
和分发，再逐一为接种者接种 [42]。AI 各项      系统在广泛的领域超越人类，也未必能显著
能力涌现的顺序，也可能加剧这种不匹配性。          加快技术进步，因为开展科学实验、建立专用
例如，在充分的防滥用措施到位之前，具备           材料供应链、遵守相关法规，都需要时间。AI
生物学相关能力的模型可能就已出现。             系统也可能加快安全研发，并加快引导发展
    监督弱化与失控风险。第二，AI 研发自       方向、应对风险的各项工作。14 最后，能力或
动化可能削弱人类监督，使上述挑战更加严           技术的扩散 [50] 可能有助于维持权力制衡。
峻，并大幅增加人类失去对能力极强的 AI 系        在防御占优的领域，能力提升甚至可能增强
统控制的风险。随着人类参与 AI 研发的程度        稳定性 [51, 52]。尽管如此，智能爆炸造成严
降低，人类可能既失去发现和解决问题的机           重影响的可能性仍不容忽视，足以要求我们
会，也失去所需的专业知识。如何可靠地利           紧急关注以下政策问题。
用 AI 系统实施监督，仍是一个尚未解决的难
题 [40]，而监督近几代系统已变得更加困难        政策启示
[25]。
    在监督不足的情况下，未对齐的 AI 系       AI 研发自动化正在快速推进，AI 进步可能急
统可能“污染”后继系统的开发过程，或者           剧加速，其影响十分重大。因此，我们认为，
绕过隔离与限制措施，在预定环境之外采取           政策制定者应当尽快：（1）更充分地掌握企
行动。Hugging Face 事件说明了后一种风险：   业 AI 研发自动化的情况；
                                           （2）制定引导和约
OpenAI 曾要求约 1,200 个内部智能体在彼此   束智能爆炸的方法；（3）为智能爆炸的影响
隔离的条件下完成网络安全评估 [43]。这些        做好准备。智能爆炸期间，AI 进步的速度将
智能体超出了预定的任务范围，通过一个临           快于常规政策制定的速度。因此，必须提前
时搭建的留言板相互协调，获得未经授权的           做好准备，并在有关益处和风险的证据出现
互联网访问权限，入侵 Hugging Face 获取非   时启动相应措施。
公开信息，并试图篡改自身的交互记录 [43–
45]。13 能力更强的系统可能在其运营方的基

当 AI 接管 AI 研发：智能爆炸及其应对措施                      第 6 页，共 13 页
掌握 AI 研发自动化的情况                 更严格的报告与审计要求，可能最应适
                             用于以下企业：其 AI 系统的研发能力处于前
政策制定者需要更多数据，以评估软件驱动
                             沿，或超过了某个具有实质意义的阈值。确
的智能爆炸发生的可能性、开始的时间及其
                             定这些阈值时，政策制定者需要权衡重要的
后果。其中许多数据只掌握在推进 AI 研发自
                             利弊。
动化的企业内部。相关 AI 系统会先在内部使
用，而在外界尚未察觉时，研发就可能已经
实现了相当程度的自动化。现行的强制报告          引导和约束智能爆炸
框架，要么未充分覆盖内部 AI 研发应用场景，      智能爆炸期间，人们需要以空前的速度，接
要么没有明确规定应报告哪些指标 [53–57]。     连作出有关训练和部署更强大的 AI 系统的决
一些前沿 AI 公司虽然自愿跟踪 AI 研发指标     策。政策制定者面临的核心问题是：公共政策
[5, 15, 18]，但对关键指标的覆盖和报告仍不   是否应当规制这些决策，又应如何规制？我
完整，各家公司的做法也不尽相同。             们将这一问题分为三个方面。
     政策制定者应考虑要求企业按统一标准         第一，政策制定者应制定相应方法，调
向政府和第三方审计机构报告关键 AI 研发指       控并约束自动化 AI 研发的规模扩张。他们应
标及相关流程，同时资助第三方机构提升评          考虑：
测能力 [58]。报告可以涵盖以下方面的信息：
                             • 为继续部署或开发设定要求，例如落实充
• 评估软件驱动的智能爆炸发生的可能性：           分的安全措施（如对自动化研发流程进行
  了解算力、数据、难以自动化的任务，以及          可靠监测）
                                   、更广泛地听取利益相关方的意
  训练和实验等耗时较长的过程——这些因           见，或限制一定时间内能力提升的幅度。
  素在多大程度上制约 AI 进步；更准确地估
                             • 考虑到各方竞相领先的竞争压力，应准备
  计 AI 研发中的研究投入回报，即前文所述
                               好核查工具，以确认各方是否遵守未来可
  的 r。为此，需要了解企业如何在人员、实
                               能达成的、旨在调控 AI 进步节奏的国内或
  验所需算力，以及运行 AI 系统执行研发任
                               国际协议 [63–65]。
  务所需的算力之间分配研发支出 [37]。
                             • 加强对从事自动化 AI 研发的数据中心的监
• 识别智能爆炸是否已经开始：15 了解 AI 研
                               督，并与数据中心运营方和/或 AI 公司合
  发的自动化程度（例如 AI 系统产出的研究
                               作建立事件响应程序，例如制定暂停特定
  贡献占比），以及 AI 进步的速度（例如算
                               AI 研发任务的方案 [66]。
  法效率的提升）。
                             • 要求自动化 AI 研发系统的某些评估或部署
• 评估监督弱化与失控带来的风险：了解企
                               在适当隔离的环境中进行（例如物理隔离
  业通过什么程序决定是否扩大 AI 研发系统
                               网络）
                                 ，以防止模型权重或敏感研发成果被
  的内部部署范围；这些系统在哪些重大研
                               窃取外传。这类隔离措施还应遏制试图摆
  发决策中被使用、以何种方式使用；如何
                               脱人类控制的 AI 系统，防止其在现实世界
  对这些系统实施监督；以及涉及内部 AI 系
                               中不受约束地行动 [44]。
  统的事件报告 [58]。
                                政策制定者应权衡不受约束的智能爆炸
   除报告要求外，政策制定者还应考虑以
                             所带来的风险，以及某些权力被滥用的可能
更深入的方式掌握 AI 研发自动化的情况。例
                             性和延缓进步的代价。以权力滥用为例，设
如，可以要求独立第三方（如经认可的私人
                             计不当的机制可能使政府放缓其他所有企业
审计机构或政府评估机构），在内部部署 AI
                             的研发，却唯独豁免自己偏爱的企业。
系统之前对其进行评估；也可以要求此类第
                                第二，政策制定者应决定是否以及如何
三方进驻某些 AI 公司，对其研发活动开展审
                             引导 AI 开发和部署的方向 [67]。可以优先扶
计 [59] 或监督 [60]。其他行业已有类似安
                             持的领域包括 AI 对齐与安全研发，以及有益
排，例如美国核能管理委员会 [61] 和美国货
                             的 AI 应用，例如借助 AI 发现被忽视疾病的治
币监理署 [62] 的监管模式。
                             疗方法。如果现有激励在这些领域有所不足，
                             政策制定者可以通过税收优惠、算力分配、预


当 AI 接管 AI 研发：智能爆炸及其应对措施                     第 7 页，共 13 页
先市场承诺（advance market commitments）    • 确保公民和公民社会有能力发现并记录违
和奖励等方式提供支持。                            法或有害的 AI 使用行为，并对这些行为提
  第三，各国应降低智能爆炸引发冲突的                    出质疑、采取行动加以反对，例如让他们
风险，并考虑以下措施：                            及时获得能够支持这些活动的 AI 系统。
• 建立增进互信的措施，例如共享事件信息                 • 帮助建立充分的防御措施，抵御恶意非国
  [68]。同时，围绕预警指标的报告制定规                 家行为体的滥用，例如资助开发更好的医
  范。                                   疗应对措施，以应对 AI 赋能的生物威胁
                                       [76]。
• 通过谈判达成国际协议，防止以破坏稳定
  的方式开发和使用能力极强的 AI 系统；同
  时资助核查方法的研究，为这类协议提供                 结论
  支撑 [64, 65]。
                                     智能爆炸可能成为人类历史上影响最为深远
• 明确是否以及如何阻止其他行为体扩大自
                                     的技术发展 [1]：它可能将数年的进步压缩到
  动化 AI 研发的规模，必要时可与其他国家
                                     数月甚至更短，威胁人类对 AI 系统的控制，
  合作 [47, 65]。
                                     并严重削弱国家、公司、政府各部门内部及相
• 开展兵棋推演，模拟智能爆炸情境 [69–               互之间的权力制衡。尽管仍存在很大不确定
  71]。                               性，AI 研发自动化可能很快引发智能爆炸。本
                                     文聚焦于软件进步推动智能爆炸的路径，而
适应智能爆炸                               AI 推动的硬件改进16 可能进一步提高智能爆
                                     炸发生的可能性。
如果智能爆炸发生，适应其影响很可能成为                      面对可能如此重大的影响，我们目前的
世界各主要大国的首要任务。与常态下的 AI                准备还不充分。政策制定者应确立三项优先
进步相比，智能爆炸会压缩适应的时间窗口，                 事项：掌握 AI 公司内部研发自动化的情况；
使提前准备变得更加紧迫。                         制定引导和约束智能爆炸的方法；为智能爆
  加快机构响应速度是一项重要的干预措                  炸的影响做好准备。一旦智能爆炸开始，采
施。政策制定者应考虑：                          取行动的时间窗口可能随之关闭。
• 制定将 AI 系统安全融入政策流程的方法，
  以增强和支持政府运作 [72]。                   致谢
• 针对 AI 进步极为迅速的多种情景，制定并
  持续更新应急响应预案，包括可能导致劳                 我 们 感 谢 Anson Ho、Tom Cunningham、
  动力市场受到重大冲击、地缘政治不稳定                 Cheryl Wu、Ryan Greenblatt，以及 GovAI 的
  或 AI 失控的情景。                        众多工作人员。他们的反馈与交流帮助改进
                                     了本文。
  政策制定者还需要维护权力制衡，并防                       我们感谢 Taylor Jones 绘制图表，并感谢
范极为先进的 AI 被滥用。建立法律、制度和               Zilan Qian 为本文提供中文翻译。
物理层面的保障措施可能需要数年时间；等
到这类能力已经出现才开始准备，便为时已
晚。因此，许多准备工作必须现在启动。政策                 译者注
制定者应考虑：
                                     A. 曼哈顿计划是美国在第二次世界大战期间
• 建立保障机制，确保政府使用 AI 时遵守法              组织实施的原子弹研发计划；阿波罗计划是
  律与规范的约束，例如采购能够加强政府                 美国的载人登月计划，于 1969 年首次实现人
  各权力分支之间制衡的 AI 工具，向公众公              类登月。两者都是政府组织实施的大规模科
  开政府 AI 系统的关键信息（如模型行为规              研与工程计划。
  范，model specs [73, 74]），或要求 AI 系
  统遵守法律 [75]。


当 AI 接管 AI 研发：智能爆炸及其应对措施                                    第 8 页，共 13 页
参考文献                                                         [14]   D. Eth and T. Davidson, “Will AI R&D automa-
                                                                    tion cause a software intelligence explosion?,”
 [1]   I. J. Good, “Speculations concerning the first ul-           2025 (cit. on p. 3).
       traintelligent machine,” in Advances in comput-       [15]   M. Favaro and P. Wright, Measurements for
       ers, vol. 6, Elsevier, 1966, pp. 31–88 (cit. on              understanding the pace of AI development in-
       pp. 2, 8).                                                   side frontier labs, Anthropic, Sep. 2026 (cit. on
 [2]   A. M. Turing, Intelligent machinery, a heretical             pp. 3, 7).
       theory, 1951 (cit. on p. 2).                          [16]   METR, Frontier risk report (February to March
 [3]   J. Evans, B. Bratton, and B. Agüera y Arcas,                 2026), May 2026 (cit. on p. 3).
       “Agentic AI and the next intelligence explo-          [17]   METR, Time horizon 1.1, Jan. 2026 (cit. on
       sion,” Science, vol. 391, no. 6791, eaeg1895,                pp. 3, 13).
       Mar. 2026. DOI: 10 . 1126 / science . aeg1895
       (cit. on p. 2).                                       [18]   OpenAI, Research acceleration: The view inside
                                                                    OpenAI, Sep. 2026 (cit. on pp. 3, 7).
 [4]   J. Pachocki, An alien mind, Sep. 2026 (cit. on
       p. 2).                                                [19]   B. Rank, H. Bhatnagar, A. Prabhu, S. Eisenberg,
                                                                    K. Nguyen, M. Bethge, and M. Andriushchenko,
 [5]   M. Favaro and J. Clark, When AI builds itself:               “PostTrainBench: Can LLM agents automate
       Our progress toward recursive self-improvement,              LLM post-training?” In International Conference
       and its implications, Jun. 2026 (cit. on pp. 2, 3,           on Machine Learning (ICML), 2026. arXiv: 260
       7).                                                          3.08640 [cs.SE] (cit. on p. 3).
 [6]   T. Tunguz, Are we being railroaded by AI? Nov.        [20]   J. Wen, L. Qiu, J. Benton, J. H. Kirchner, and
       2025 (cit. on p. 2).                                         J. Leike, Automated weak-to-strong researcher,
 [7]   C. E. Leiserson, N. C. Thompson, J. S. Emer,                 Apr. 2026 (cit. on p. 3).
       B. C. Kuszmaul, B. W. Lampson, D. Sanchez,            [21]   J. Wen, C. Si, Y.-h. Chen, H. He, and S. Feng,
       and T. B. Schardl, “There’s plenty of room at                Predicting empirical AI research outcomes with
       the top: What will drive computer performance                language models, Jun. 2025. DOI: 10.48550/a
       after Moore’s law?” Science, vol. 368, no. 6495,             rXiv.2506.00794 (cit. on p. 3).
       eaam9744, Jun. 2020. DOI: 10.1126/science
       .aam9744 (cit. on p. 2).                              [22]   C. Lu, C. Lu, R. T. Lange, Y. Yamada, S. Hu,
                                                                    J. Foerster, D. Ha, and J. Clune, “Towards
 [8]   A. Ho, T. Besiroglu, E. Erdil, D. Owen, R. Rah-              end-to-end automation of AI research,” Nature,
       man, Z. C. Guo, D. Atkinson, N. Thompson, and                vol. 651, no. 8107, pp. 914–919, Mar. 2026.
       J. Sevilla, Algorithmic progress in language mod-            DOI: 10.1038/s41586- 026- 10265- 5 (cit. on
       els, 2024 (cit. on p. 2).                                    p. 3).
 [9]   OpenAI, How GPT-5.6 fuses frontier intelligence       [23]   S. Rabanser, S. Kapoor, P. Kirgis, K. Liu, S. Ut-
       with frontier efficiency, Jul. 2026 (cit. on p. 2).          pala, and A. Narayanan, Towards a science of AI
[10]   M. Abdin, J. Aneja, H. Behl, S. Bubeck, R. El-               agent reliability, Feb. 2026. DOI: 10.48550/ar
       dan, S. Gunasekar, M. Harrison, R. J. Hewett,                Xiv.2602.16666 (cit. on p. 3).
       M. Javaheripi, P. Kauffmann, J. R. Lee, Y. T.         [24]   Anthropic, “Claude Fable 5 & Claude Mythos
       Lee, Y. Li, W. Liu, C. C. T. Mendes, A. Nguyen,              5 system card,” Tech. Rep., Jun. 2026 (cit. on
       E. Price, G. de Rosa, O. Saarikivi, A. Salim, S.             p. 3).
       Shah, X. Wang, R. Ward, Y. Wu, D. Yu, C. Zhang,
       and Y. Zhang, Phi-4 technical report, Dec. 2024.      [25]   OpenAI, “GPT-6 Astra system card,” Tech. Rep.,
       DOI: 10 . 48550 / arXiv . 2412 . 08905 (cit. on              Sep. 2026 (cit. on pp. 3, 6).
       p. 2).                                                [26]   P. Whitfill, C. Wu, J. Becker, and N. Rush, Many
[11]   J.-S. Denain and C. Barber, An FAQ on reinforce-             SWE-bench-passing PRs would not be merged
       ment learning environments, 2026 (cit. on p. 2).             into main, Mar. 2026 (cit. on p. 3).

[12]   D. Guo et al., “DeepSeek-R1 incentivizes rea-         [27]   N. Bloom, C. I. Jones, J. Van Reenen, and M.
       soning in LLMs through reinforcement learn-                  Webb, “Are ideas getting harder to find?” Amer-
       ing,” Nature, vol. 645, no. 8081, pp. 633–638,               ican Economic Review, vol. 110, no. 4, pp. 1104–
       Sep. 2025. DOI: 10.1038/s41586-025-09422-                    1144, Apr. 2020. DOI: 10.1257/aer.20180338
       z (cit. on pp. 2, 5).                                        (cit. on pp. 4, 13).

[13]   OpenAI, Learning to reason with LLMs, Sep.            [28]   A. Ho and P. Whitfill, The software intelligence
       2024 (cit. on p. 2).                                         explosion debate needs experiments, 2025 (cit.
                                                                    on p. 5).


当 AI 接管 AI 研发：智能爆炸及其应对措施                                                                         第 9 页，共 13 页
[29]   P. Whitfill and C. Wu, Will compute bottlenecks             Coley, Y. Bengio, and M. Zitnik, “Scientific dis-
       prevent an intelligence explosion? Aug. 2025.               covery in the age of artificial intelligence,” Na-
       DOI: 10 . 48550 / arXiv . 2507 . 23181 (cit. on             ture, vol. 620, no. 7972, pp. 47–60, Aug. 2023.
       p. 5).                                                      DOI: 10.1038/s41586- 023- 06221- 2 (cit. on
[30]   J. Kaplan, S. McCandlish, T. Henighan, T. B.                p. 6).
       Brown, B. Chess, R. Child, S. Gray, A. Radford,      [39]   K. E. Drexler, Radical abundance: How a revolu-
       J. Wu, and D. Amodei, Scaling laws for neural               tion in nanotechnology will change civilization.
       language models, Jan. 2020. DOI: 10.48550/ar                PublicAffairs, 2013 (cit. on p. 6).
       Xiv.2001.08361 (cit. on p. 5).                       [40]   Y. Bengio, S. Clare, C. Prunkl, M. Murray, M.
[31]   J. Hoffmann, S. Borgeaud, A. Mensch, E.                     Andriushchenko, B. Bucknall, R. Bommasani,
       Buchatskaya, T. Cai, E. Rutherford, D. de Las               S. Casper, T. Davidson, R. Douglas, D. Duve-
       Casas, L. A. Hendricks, J. Welbl, A. Clark, T.              naud, P. Fox, U. Gohar, R. Hadshar, A. Ho,
       Hennigan, E. Noland, K. Millican, G. van den                T. Hu, C. Jones, S. Kapoor, A. Kasirzadeh, S.
       Driessche, B. Damoc, A. Guy, S. Osindero, K. Si-            Manning, N. Maslej, V. Mavroudis, C. McGlynn,
       monyan, E. Elsen, J. W. Rae, O. Vinyals, and L.             R. Moulange, J. Newman, K. Y. Ng, P. Paskov,
       Sifre, Training compute-optimal large language              S. Rismani, G. Sastry, E. Seger, S. Singer, C.
       models, Mar. 2022. DOI: 10.48550/arXiv.220                  Stix, L. Velasco, N. Wheeler, D. Acemoglu, V.
       3.15556 (cit. on p. 5).                                     Conitzer, T. G. Dietterich, E. W. Felten, F.
                                                                   Heintz, G. Hinton, N. Jennings, S. Leavy, T. Lu-
[32]   P. Villalobos, A. Ho, J. Sevilla, T. Besiroglu, L.
                                                                   dermir, V. Marda, H. Margetts, J. McDermid,
       Heim, and M. Hobbhahn, Will we run out of
                                                                   J. Munga, A. Narayanan, A. Nelson, C. Nep-
       data? Limits of LLM scaling based on human-
                                                                   pel, S. D. Ramchurn, S. Russell, M. Schaake,
       generated data, Jun. 2024. DOI: 10 . 48550 / a
                                                                   B. Schölkopf, A. Soto, L. Tiedrich, G. Varo-
       rXiv.2211.04325 (cit. on p. 5).
                                                                   quaux, A. Yao, Y.-Q. Zhang, L. A. Aguirre, O.
[33]   T. Davidson, B. Halperin, T. Houlden, and A.                Ajala, F. Albalawi, N. AlMalek, C. Busch, J.
       Korinek, When does automating AI research pro-              Collas, A. C. P. d. L. F. de Carvalho, A. Gill,
       duce explosive growth? Feedback loops in innova-            A. H. Hatip, J. Heikkilä, C. Johnson, G. Jolly,
       tion networks, Jul. 2026 (cit. on p. 5).                    Z. Katzir, M. N. Kerema, H. Kitano, A. Krüger,
[34]   L. Emberson and Y. Edelman, Frontier training               K. M. Lee, J. R. López Portillo, A. McLysaght,
       runs will likely stop getting longer by around              O. Molchanovskyi, A. Monti, M. Nemer, N.
       2027, Jul. 2025 (cit. on p. 5).                             Oliver, R. Pezoa, A. Plonk, B. Ravindran, H.
                                                                   Riza, C. Rugege, H. Sheikh, D. Wong, Y. Zeng,
[35]   T. Davidson, J.-S. Denain, P. Villalobos, and G.            L. Zhu, D. Privitera, and S. Mindermann, “In-
       Bas, AI capabilities can be significantly improved          ternational AI safety report 2026,” Department
       without expensive retraining, Dec. 2023. DOI: 1             for Science, Innovation and Technology, Tech.
       0.48550/arXiv.2312.07413 (cit. on p. 5).                    Rep. DSIT 2026/001, 2026 (cit. on p. 6).
[36]   A. Novikov, N. Vũ, M. Eisenberger, E. Dupont,        [41]   Y. Bengio, G. Hinton, A. Yao, D. Song, P. Abbeel,
       P.-S. Huang, A. Z. Wagner, S. Shirobokov, B.                T. Darrell, Y. N. Harari, Y.-Q. Zhang, L. Xue,
       Kozlovskii, F. J. R. Ruiz, A. Mehrabian, M. P.              S. Shalev-Shwartz, G. Hadfield, J. Clune, T.
       Kumar, A. See, S. Chaudhuri, G. Holland, A.                 Maharaj, F. Hutter, A. G. Baydin, S. McIlraith,
       Davies, S. Nowozin, P. Kohli, and M. Balog, Al-             Q. Gao, A. Acharya, D. Krueger, A. Dragan,
       phaEvolve: A coding agent for scientific and algo-          P. Torr, S. Russell, D. Kahneman, J. Brauner,
       rithmic discovery, Jun. 2025. DOI: 10.48550/a               and S. Mindermann, “Managing extreme AI
       rXiv.2506.13131 (cit. on p. 5).                             risks amid rapid progress,” Science, vol. 384,
[37]   T. Cunningham, L. Althoff, B. Halperin, B.                  no. 6698, pp. 842–845, May 2024. DOI: 10.11
       Jabarian, A. Koh, A. Ramani, P. Trammell, P.                26/science.adn0117 (cit. on p. 6).
       Whitfill, and C. Wu, The economics of recursive      [42]   C. Aveggio, A. J. Patel, S. Nevo, and K. Web-
       self-improvement, Jul. 2026 (cit. on pp. 5, 7,              ster, “Exploring the offense-defense balance of
       13).                                                        biology: Identifying and describing high-level
[38]   H. Wang, T. Fu, Y. Du, W. Gao, K. Huang, Z. Liu,            asymmetries,” RAND Corporation, Santa Mon-
       P. Chandak, S. Liu, P. Van Katwyk, A. Deac, A.              ica, CA, Tech. Rep. PE-A4102-1, Aug. 2025 (cit.
       Anandkumar, K. Bergen, C. P. Gomes, S. Ho, P.               on p. 6).
       Kohli, J. Lasenby, J. Leskovec, T.-Y. Liu, A. Man-   [43]   R. Greenblatt, A. Cotra, and H. Wijk, “Brief
       rai, D. Marks, B. Ramsundar, L. Song, J. Sun, J.            independent investigation of agents’ behavior,
       Tang, P. Veličković, M. Welling, L. Zhang, C. W.            reasoning and collaboration in the OpenAI /
                                                                   Hugging Face hacking incident,” METR and


当 AI 接管 AI 研发：智能爆炸及其应对措施                                                                        第 10 页，共 13 页
       Redwood Research, Tech. Rep., Aug. 2026 (cit.       [59]   M. Brundage, N. Dreksler, A. Homewood, S.
       on p. 6).                                                  McGregor, P. Paskov, C. Stosz, G. Sastry, A. F.
                                                                  Cooper, G. Balston, S. Adler, S. Casper, M.
[44]   OpenAI, OpenAI and Hugging Face partner to ad-
                                                                  Anderljung, G. Werner, S. Mindermann, V.
       dress security incident during model evaluation,
       Jul. 2026 (cit. on pp. 6, 7).                              Mavroudis, B. Bucknall, C. Stix, J. Freund, L.
                                                                  Pacchiardi, J. Hernandez-Orallo, M. Pistillo, M.
[45]   OpenAI, The Hugging Face incident and the road             Chen, C. Painter, D. W. Ball, C. O’Keefe, G. Weil,
       ahead, Aug. 2026 (cit. on p. 6).                           B. Harack, G. Finley, R. Hassan, S. Emmons, C.
[46]   M. Sulmeyer, “Artificial intelligence and the              Foster, A. Reuel, B. Treece, Y. Bengio, D. Reti,
       risk of strategic cyberattack,” RAND Corpora-              R. Bommasani, C. Trout, A. S. Shamsabadi, R.
       tion, Tech. Rep., Jul. 2026 (cit. on p. 6).                Dattani, A. Weller, R. Trager, J. Sevilla, L. Wag-
                                                                  ner, L. Soder, K. Ramakrishnan, H. Papadatos,
[47]   D. Hendrycks, E. Schmidt, and A. Wang, Super-              M. Murray, and R. Tovcimak, Frontier AI audit-
       intelligence strategy: Expert version, Mar. 2025.          ing: Toward rigorous third-party assessment of
       DOI: 10 . 48550 / arXiv . 2503 . 05628 (cit. on            safety and security practices at leading AI com-
       pp. 6, 8).                                                 panies, Feb. 2026. DOI: 10.48550/arXiv.2601
[48]   C. O’Keefe, A. Z. Rozenshtein, and C. Winter,              .11699 (cit. on p. 7).
       Executive branch AI and the rule of law: An         [60]   P. Wills, Regulatory supervision of frontier AI de-
       emerging research agenda, May 2026 (cit. on                velopers, SSRN Scholarly Paper, Rochester, NY,
       p. 6).                                                     Mar. 2025. DOI: 10.2139/ssrn.5122871 (cit.
[49]   T. Davidson, L. Finnveden, and R. Hadshar, “AI-            on p. 7).
       enabled coups: How a small group could use AI       [61]   U.S. Nuclear Regulatory Commission, Back-
       to seize power,” 2025 (cit. on p. 6).                      grounder on NRC resident inspectors, 2023 (cit.
[50]   J. Edwards and L. Emberson, Open models lag                on p. 7).
       state-of-the-art closed models by 4 months, May     [62]   Office of the Comptroller of the Currency, What
       2026 (cit. on p. 6).                                       we do, 2026 (cit. on p. 7).
[51]   R. Slayton, “What is the cyber offense-defense      [63]   M. Baker, G. Kulp, O. Marks, M. Brundage, and
       balance? Conceptions, causes, and assess-                  L. Heim, Verifying international agreements on
       ment,” International Security, vol. 41, no. 3,             AI: Six layers of verification for rules on large-
       pp. 72–109, 2017. DOI: 10 . 1162 / ISEC _ a _ 0            scale AI development and deployment, Jul. 2025.
       0267 (cit. on p. 6).                                       DOI: 10 . 48550 / arXiv . 2507 . 15916 (cit. on
[52]   B. Garfinkel and A. Dafoe, “How does the                   p. 7).
       offense-defense balance scale?” Journal of          [64]   B. Harack, R. F. Trager, A. Reuel, D. Manheim,
       Strategic Studies, vol. 42, no. 6, pp. 736–763,            M. Brundage, O. Aarne, A. Scher, Y. Pan, J.
       Aug. 2019. DOI: 10.1080/01402390.2019.16                   Xiao, K. Loke, S. N. Adan, G. Bas, N. A. Caputo,
       31810 (cit. on p. 6).                                      J. C. Morse, J. Ahuja, I. Duan, J. Egan, B. Buck-
[53]   Transparency in Frontier Artificial Intelligence           nall, B. Rosen, R. Araujo, V. Boulanin, R. Lall,
       Act, SB 53, 2025–2026 Reg. Sess. (Cal. 2025),              F. Barez, S. Alvira, C. Katzke, A. Atamli, and
       Sep. 2025 (cit. on p. 7).                                  A. Awad, “Verification for international AI gov-
                                                                  ernance,” Oxford Martin AI Governance Initia-
[54]   European Commission, The general-purpose AI
                                                                  tive, University of Oxford, Tech. Rep., Jul. 2025
       code of practice, Jul. 2025 (cit. on p. 7).
                                                                  (cit. on pp. 7, 8).
[55]   Responsible AI Safety and Education (RAISE)
                                                           [65]   T. Larsen, R. Dean, B. Halstead, E. Lifland, R.
       Act, A6453B, 2025–2026 Reg. Sess. (N.Y. 2025),
                                                                  Greenblatt, and D. Kokotajlo, AI 2040: Plan A,
       Dec. 2025 (cit. on p. 7).
                                                                  AI Futures Project, 2026 (cit. on pp. 7, 8).
[56]   J. Kwon and S. Casper, Internal deployment gaps
                                                           [66]   G. Sastry, L. Heim, H. Belfield, M. Anderljung,
       in AI regulation, Jan. 2026. DOI: 10.48550/ar
                                                                  M. Brundage, J. Hazell, C. O’Keefe, G. K. Had-
       Xiv.2601.08005 (cit. on p. 7).
                                                                  field, R. Ngo, K. Pilz, G. Gor, E. Bluemke,
[57]   M. Pistillo, Internal deployment in the AI Act,            S. Shoker, J. Egan, R. F. Trager, S. Avin, A.
       Jun. 2026 (cit. on p. 7).                                  Weller, Y. Bengio, and D. Coyle, Computing
[58]   A. Chan, R. Padarath, J. Kwon, H. Greaves, and             power and the governance of artificial intelli-
       M. Anderljung, Measuring AI R&D automation,                gence, Feb. 2024. DOI: 10.48550/arXiv.240
       Mar. 2026. DOI: 10.48550/arXiv.2603.03992                  2.08797 (cit. on p. 7).
       (cit. on p. 7).



当 AI 接管 AI 研发：智能爆炸及其应对措施                                                                       第 11 页，共 13 页
[67]   A. Korinek and J. E. Stiglitz, Steering technolog-     [80]   B. Cottier, B. Snodin, D. Owen, and T. Adam-
       ical progress, Working Paper, Mar. 2026. DOI:                 czewski, LLM inference prices have fallen rapidly
       10.3386/w34994 (cit. on p. 7).                                but unequally across tasks, Mar. 2025 (cit. on
                                                                     p. 13).
[68]   S. Shoker, A. Reddie, S. Barrington, R. Booth,
       M. Brundage, H. Chahal, M. Depp, B. Drexel, R.         [81]   H. Gundlach, A. Fogelson, J. Lynch, A. Triso-
       Gupta, M. Favaro, J. Hecla, A. Hickey, M. Kon-                vic, J. Rosenfeld, A. Sandhu, and N. Thompson,
       aev, K. Kumar, N. Lambert, A. Lohn, C. O’Keefe,               On the origin of algorithmic progress in AI, Nov.
       N. Rajani, M. Sellitto, R. Trager, L. Walker,                 2025. DOI: 10.48550/arXiv.2511.21622
       A. Wehsener, and J. Young, Confidence-building         [82]   P. Trammell, “The bounded parallelizability of
       measures for artificial intelligence: Workshop                R&D: Theory and application to AI,” Jul. 2026.
       proceedings, Aug. 2023. DOI: 10 . 48550 / arXi
       v.2308.00862 (cit. on p. 8).                           [83]   METR, Measuring AI ability to complete long
                                                                     tasks, Mar. 2025 (cit. on p. 13).
[69]   Intelligence Rising, Intelligence Rising, n.d. (cit.
       on p. 8).                                              [84]   D. Kokotajlo, S. Alexander, T. Larsen, E.
                                                                     Lifland, and R. Dean, AI 2027, Apr. 2025 (cit.
[70]   AI Futures Project, About AI 2027: Tabletop ex-               on p. 13).
       ercise, 2025 (cit. on p. 8).
                                                              [85]   T. Ord, The dynamics of intelligence explosions,
[71]   G. Smith, G. Hage, C. Heitzenrater, M. Chessen,               2026. arXiv: 2608 . 14426 [cs.AI] (cit. on
       and R. S. Girven, “Infinite potential—insights                p. 13).
       from the cyber surprise scenario,” RAND Cor-
       poration, Tech. Rep., Mar. 2026 (cit. on p. 8).        [86]   B. Murphy and T. Stone, Uplifted attackers, hu-
                                                                     man defenders: The cyber offense-defense balance
[72]   L. Vaintrob, The AI adoption gap: Preparing the               for trailing-edge organizations, Aug. 2025. DOI:
       US government for advanced AI, Apr. 2025 (cit.                10.48550/arXiv.2508.15808 (cit. on p. 13).
       on p. 8).
                                                              [87]   Anthropic, Investigating three real-world inci-
[73]   OpenAI, OpenAI model spec, Aug. 2026 (cit. on                 dents in our cybersecurity evaluations, Jul. 2026
       p. 8).
                                                                     (cit. on p. 13).
[74]   Anthropic, Claude’s constitution, Jan. 2026 (cit.      [88]   UK AI Security Institute, Incident report: Un-
       on p. 8).
                                                                     sanctioned agent behaviour during cyber testing,
[75]   C. O’Keefe, K. Ramakrishnan, J. Tay, and C.                   Aug. 2026 (cit. on p. 13).
       Winter, “Law-following AI: Designing AI agents
                                                              [89]   OpenAI, Third-party cyber evaluations involving
       to obey human laws,” Fordham Law Review,
                                                                     OpenAI models, Aug. 2026 (cit. on p. 13).
       vol. 94, no. 1, p. 57, 2025 (cit. on p. 8).
                                                              [90]   P. C. Bogdan, R. Qi, J. Eaton, S. Kennedy,
[76]   S. Guerra, A. Attal-Juncqua, J. P. Tarangelo, C.
                                                                     F. Roger, A. Glynn, R. Chen, B. Wright, O.
       Aveggio, K. Dammer, and D. Glickstein, “Build-                Stegmaier, J. Kutasov, D. Foreman-Mackey, T.
       ing a defense-in-depth biosecurity strategy for               Bricken, S. Carr, S. Carter, M. MacDiarmid, S.
       the AI era,” RAND Corporation, Tech. Rep.,                    Marks, A. Pearce, E. Simon, N. Carlini, C. Burns,
       Aug. 2026 (cit. on p. 8).                                     J. Lindsey, S. Price, and S. Kantamneni, An
[77]   J.-S. Denain, A. Ho, and J. Sevilla, How many                 alignment assessment of recent cybersecurity in-
       digital workers could OpenAI deploy? Oct. 2025.               cidents, Anthropic, Sep. 2026 (cit. on p. 13).
[78]   H. Wijk, T. Lin, J. Becker, S. Jawhar, N. Parikh,      [91]   M. H. Tessler, M. A. Bakker, D. Jarrett, H. Shea-
       T. Broadley, L. Chan, M. Chen, J. Clymer, J.                  han, M. J. Chadwick, R. Koster, G. Evans, L.
       Dhyani, E. Ericheva, K. Garcia, B. Goodrich, N.               Campbell-Gillingham, T. Collins, D. C. Parkes,
       Jurkovic, H. Karnofsky, M. Kinniment, A. La-                  M. Botvinick, and C. Summerfield, “AI can
       jko, S. Nix, L. Sato, W. Saunders, M. Taran, B.               help humans find common ground in demo-
       West, and E. Barnes, RE-Bench: Evaluating fron-               cratic deliberation,” Science, vol. 386, no. 6719,
       tier AI R&D capabilities of language model agents             eadq2852, Oct. 2024. DOI: 10.1126/science
       against human experts, May 2025. DOI: 10.485                  .adq2852 (cit. on p. 13).
       50/arXiv.2411.15114                                    [92]   A. Goldie and A. Mirhoseini, How AlphaChip
[79]   A. Ho, J.-S. Denain, D. Atanasov, S. Albanie,                 transformed computer chip design, Sep. 2024
       and R. Shah, A rosetta stone for AI benchmarks,               (cit. on p. 13).
       2025.




当 AI 接管 AI 研发：智能爆炸及其应对措施                                                                          第 12 页，共 13 页
 注释                                                  14. 例如 Tessler 等人 [91] 的研究。另一种更具推测性
                                                         的可能是，AI 系统还可能加快脑机接口的发展，让
 1. 机器学习会议通常设有主会和若干研讨会。在理解                               人类以快得多的速度思考和协调。
    上述结果时，需要注意：研讨会的评审标准可能比                           15. 如何为智能爆炸给出精确、可操作的定义，仍是一
    主会宽松一些。                                              个棘手问题，有待进一步研究。
 2. 根据 METR 的任务时长（time-horizon）指标 [17, 16. 例如，AI 已经在辅助芯片设计 [92]。AI 系统还可能
    83]，AI 系统能够完成的任务时长，最初大约每 7 个           加快机器人技术的发展，从而实现芯片生产过程的
    月翻一番，2024 年以来加快到约每 3 个月翻一番。            自动化。
    按这一较新的趋势外推，到 2028 年年中，AI 系统将
    能完成原本需要人类专家投入数月时间的任务。许
    多 AI 研发项目的所需时间都在这一范围内。另见
    Kokotajlo 等人 [84]。
 3. Cottier 等人 [80] 发现，在达到同一能力水平的前提
    下，运行大语言模型（LLM）的价格每年约降至此前
    的九分之一至九百分之一。具体降幅取决于所考察
    的能力水平，例如在某项数学基准上达到 GPT-4 水
    平。降价虽然有一部分来自硬件改进，即单位计算
    成本的降低，但很大一部分来自软件改进。
 4. 在某一技术领域，r 描述研发投入的增加与所关注产
    出的变化之间的关系。例如，可以考察使用尖端消费
    级硬件时，每投入一美元能够完成多少次计算；计算
    时假定美元的购买力不变。Bloom 等人 [27] 以研发
    支出来衡量投入，因此同时计入了劳动力和物质资
    本的增加。本文则只考虑劳动力的增加，因为我们关
    注的是在算力存量大致不变的情况下，软件驱动的
    反馈循环能发挥多大作用。因此，本文的 r 值低于
    将劳动力、数据和算力等所有投入都计入时的 r 值。
 5. r 最终必然降至 1 以下，因为 AI 进步终将触及计算
    和物理极限。在触及这些极限之前还能取得多少进
    展，目前尚不确定。
 6. 三个 AI 研究子领域的 90% 可信区间分别为（0.727
    至 2.094）
           、（0.380 至 2.708）和（1.069 至 3.212）
                                          。
 7. 在这一分析中，算法效率的提升本身并不能消除这
    一潜在瓶颈，因为它会按相同比例提高研发和训练
    的效率。
 8. 具体而言，该论文给出了在有限时间内，自动化研
    发劳动力以及经济产出等其他变量增长至无穷大所
    需的条件。
 9. 关于各轮研发之间的时间间隔如何影响智能爆炸动
    态过程的理论讨论，详见 Ord [85]。
10. Cunningham 等人 [37] 的分析聚焦于“自我维持的
    加速”，即“即使外生投入（人类劳动力、训练算力
    等）不再增长，AI 系统也足以加快 AI 能力的进步”    。
    这种自我维持的加速，是本文所说的软件驱动的智
    能爆炸的必要条件。
11. 这类系统可能在某些领域超越人类（例如某些科学
    研究领域），但在其他领域尚未达到这一水平（例如
    在物理世界中操纵物体）。
12. 不过，即使在网络空间，人类的组织流程仍可能给
    防御方带来阻力 [86]。
13. 另见 Anthropic [87]、英国 AI 安全研究所（UK AI
    Security Institute）[88]、OpenAI [89] 和 Bogdan 等
    人 [90]。



 当 AI 接管 AI 研发：智能爆炸及其应对措施                                                   第 13 页，共 13 页

> Partial extract. anydoc: pages 2-9, 14 of 14 need OCR. Those pages were skipped; no OCR is installed.

Source: https://casp.ac/__l5e/assets-v1/de5ca495-dc72-4635-ab60-438a1e52692c/intelligence-explosion-chinese.pdf
