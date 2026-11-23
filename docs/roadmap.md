# 学习路线

面向已有深度学习应用经验、想补齐系统和数学基础的计算机视觉工程师：从“会调用检测模型”提升到“理解模型从代码到硬件的全过程，能定位和优化系统级问题”。路线覆盖硬件、操作系统、网络、机器学习与深度学习，以及它们需要的数学。

## 总览

路线分两条线并行推进。系统课几乎不依赖数学，两条线互不等待；都学完后合并，做 AI 系统收尾和毕业项目。

| 阶段 | 所在线 | 内容 |
|---|---|---|
| [阶段 0](#阶段-0工具与-c-语言) | 系统 | 命令行工具、C 语言 |
| [阶段 1](#阶段-1计算机系统) | 系统 | Nand2Tetris、CS:APP 及其 Lab |
| [阶段 2](#阶段-2操作系统) | 系统 | OSTEP、MIT 6.1810 |
| [阶段 3](#阶段-3计算机网络) | 系统 | 计算机网络（Kurose & Ross）、Wireshark Labs |
| [数学 1–5](#数学线) | 数学 | 微积分、线性代数、概率论、矩阵微积分与优化、统计推断 |
| [经典机器学习](#经典机器学习) | 数学 | CS229、ISLP |
| [阶段 4](#阶段-4深度学习从零实现) | 数学 | 从零实现深度学习：Karpathy、CS231n、论文复现 |
| [阶段 5](#阶段-5工程语言与-ai-系统) | 系统，后与数学线合并 | 现代 C++、Python 机制、dlsys、CUDA、量化、TensorRT、视频编解码 |
| [毕业项目](#毕业项目端到端多路视频分析系统) | 合并 | 端到端多路视频分析系统 |

## 原则

1. **数学够用即可**：目标是读懂 ML/DL 教材和论文里的推导，不是考研刷题。积分技巧、级数敛散性证明、微分方程解法都跳过。
2. **数学严格按依赖顺序**：一元微积分 → 多元微积分 → 线性代数 → 概率论 → 矩阵微积分与优化 → 统计与机器学习。
3. **实验优先**：系统类课程的价值至少一半在 Lab。
4. **始终连接到工作**：每学完一个模块都问一句：“这和部署的模型有什么关系？”
5. **AI 当助教，不当枪手**：可以让 AI 解释概念、出练习题，但 Lab 和习题自己做。
6. **允许跳过**：标 ★ 的内容可以跳过，标 ★★★ 的不要跳。
7. **不追求一遍完美**：知识是螺旋上升的。阶段 5 的 CUDA 会让你回头重新理解阶段 1 的缓存和线性代数里的矩阵乘法。

## 环境

| 环境 | 用途 |
|---|---|
| x86-64 Linux | 阶段 0 的 C 练习（gdb、valgrind；macOS 上没有 valgrind）、阶段 1 的全部 Lab（Bomb Lab、Attack Lab 是 x86-64 Linux 二进制程序）、阶段 2 的 6.1810（RISC-V 工具链 + QEMU） |
| NVIDIA GPU | 阶段 4 的 CS231n 作业，阶段 5 的 CUDA、TensorRT、NVDEC |

---

## 阶段 0：工具与 C 语言

**目标**：能在 Linux 下熟练工作，能读写中等复杂度的 C 程序，会用 gdb 调试。

| 资源 | 说明 |
|---|---|
| **MIT The Missing Semester of Your CS Education** | Shell、Vim、Git、调试、性能分析，以 2026 年版为主，做完练习 |
| CS50（哈佛）第 1–5 周（可选） | 完全没写过 C 时用它入门 |
| 《C 程序设计语言》（*The C Programming Language*，Kernighan & Ritchie，第 2 版） | 经典、薄，读完并做部分习题 |
| 《C 语言程序设计：现代方法》（*C Programming: A Modern Approach*，K. N. King，第 2 版） | 更系统，作为备查 |

**实践**：用 C 写一个命令行图片处理小工具（读 PPM/BMP，灰度化、缩放），手动管理内存，用 `gdb` 调试、`valgrind` 查内存泄漏。

**检验**：熟练使用 Shell、Git、gdb；C 小工具能跑通并通过 valgrind 检查。

---

## 阶段 1：计算机系统

**目标**：理解程序从源代码到在硬件上运行的完整过程。

### 硬件直觉：Nand2Tetris Part I

Coursera 上的 Nand2Tetris Part I（教材《计算机系统要素》，*The Elements of Computing Systems*，Nisan & Schocken）：从与非门搭出 CPU，做完 Project 1–6（Project 6 是汇编器）。

### 主课：CMU 15-213 / CS:APP

| 资源 | 说明 |
|---|---|
| **CMU 15-213 Introduction to Computer Systems** | 2015 Fall 版公开课视频最经典（课程页链接的 Panopto 录像可匿名观看，B 站有中文字幕） |
| **教材：《Computer Systems: A Programmer's Perspective》（CS:APP, 3rd ed）** | 正文可以读 Global Edition，与北美版相同 |
| **练习题和作业：北美精装版**（ISBN 0-13-409266-X） | Global Edition 的章内练习题和章末作业由出版社另找人编写，作者说“have many errors”，且没有勘误（[勘误页](http://csapp.cs.cmu.edu/3e/errata.html)）；15-213 只认北美精装版 |
| 实验：[csapp.cs.cmu.edu 自学版 Lab](http://csapp.cs.cmu.edu/3e/labs.html) | 必做。Attack Lab 自学版运行时要加 `-q` |

第 4 版作者预计 2027 年春出版，覆盖面不会大改（[作者博客](https://csappbook.blogspot.com/2026/06/the-4th-edition-is-in-works.html)）。不必等，用第 3 版学，第 4 版出版后重读改动的章节。

| 章节 | Lab | 重要度 |
|---|---|---|
| 第 1–2 章：系统漫游、信息表示（整数、浮点） | Data Lab | ★★★ |
| 第 3 章：程序的机器级表示（x86-64 汇编） | Bomb Lab、Attack Lab | ★★★ |
| 第 4 章：处理器体系结构 | 略读，跳过 Arch Lab | ★ |
| 第 5 章：优化程序性能 | — | ★★★ |
| 第 6 章：存储器层次结构（缓存） | Cache Lab | ★★★ |
| 第 7 章：链接 | — | ★★★ |
| 第 8 章：异常控制流（进程、信号） | Shell Lab | ★★ |
| 第 9 章：虚拟内存 | Malloc Lab | ★★★ |
| 第 10–11 章：系统级 I/O、网络编程 | — | ★★ |
| 第 12 章：并发编程 | Proxy Lab | ★★★ |

每章做北美版的章内练习题（书后附答案），章末作业挑几道做。

**与 CV 部署的联系**：

- `NCHW` 与 `NHWC` 布局为何影响速度？→ 第 6 章缓存局部性
- OpenCV 预处理里多一次 `copy()` 为何变慢？→ 第 5、6、9 章
- TensorRT 插件报 `undefined symbol`？→ 第 7 章链接
- FP16 为何会溢出？→ 第 2 章浮点表示

**检验**：独立完成 Data、Bomb、Attack、Cache、Shell、Malloc、Proxy 七个 Lab；能画出一次 `malloc` 到物理内存分配的全过程。

---

## 阶段 2：操作系统

| 资源 | 说明 |
|---|---|
| **教材：《Operating Systems: Three Easy Pieces》（OSTEP）** | 免费在线 |
| **MIT 6.1810 Operating System Engineering**（原 6.S081） | 在 RISC-V 版 xv6 上做 Lab，用开学时的最新一期（写作时是 Fall 2026，[课程安排](https://pdos.csail.mit.edu/6.1810/2026/schedule.html)） |
| **教材：《xv6: a simple, Unix-like teaching operating system》** | 6.1810 配套，免费 |
| 南京大学蒋炎岩《操作系统原理》（可选） | 2025 年起由《操作系统：设计与实现》改名，中文授课质量极高，课程主页和 B 站视频公开（[课程主页](https://jyywiki.cn/OS/2026/)） |

6.1810 Fall 2026 共 9 个 Lab，**按课程原顺序全部做完**：util → syscall → pgtbl → traps → cow → lock → net → fs → mmap。后面的 Lab 依赖前面的（例如 cow 依赖 pgtbl 和 traps），打乱顺序会卡住。

| OSTEP 部分 | 6.1810 Lab |
|---|---|
| 虚拟化：进程、调度、地址空间、分页、TLB、交换 | util、syscall、pgtbl、traps、cow |
| 并发：线程、锁、条件变量、信号量、常见并发问题 | lock（per-CPU 内存分配器、读写自旋锁）；选做 2023 版的 thread lab 练线程切换 |
| 持久化：I/O 设备、磁盘、文件系统、日志 | net（网卡驱动）、fs、mmap |

**进阶参考**：《性能之巅》（*Systems Performance*，Brendan Gregg，第 2 版），学会 `perf`、火焰图，对日常工作价值极高；《Linux 内核设计与实现》（*Linux Kernel Development*，Robert Love）。

**与 CV 部署的联系**：

- DataLoader 的 `num_workers` 设多了反而慢？→ 进程、共享内存、调度
- 多路视频推理 CPU 占满、GPU 吃不饱？→ 线程模型、锁竞争
- `pin_memory=True` 是什么？→ 页锁定内存、DMA
- 容器里 OOM 被杀？→ 虚拟内存、cgroup

**检验**：完成 6.1810 全部 9 个 Lab；能解释写时复制 `fork` 的实现；能用 `perf` 给一个 PyTorch 推理脚本生成火焰图。

---

## 阶段 3：计算机网络

| 资源 | 说明 |
|---|---|
| **教材：《Computer Networking: A Top-Down Approach》（Kurose & Ross, 9th ed）** | 2025 年出版；新增 §2.2.7 HTTP/3 与 QUIC、§2.6.3 用 QUIC 做套接字编程，第 3 章补充 QUIC 和 BBR 等拥塞控制 |
| 作者官方配套视频（[gaia.cs.umass.edu/kurose_ross](https://gaia.cs.umass.edu/kurose_ross/lectures.php)） | 写作时**仍基于第 8 版**：第 2 章 HTTP 只讲到 HTTP/2，第 8 章没有视频。HTTP/3、QUIC 和 TLS 靠读书 |
| **Wireshark Labs**（[教材官网](https://gaia.cs.umass.edu/kurose_ross/wireshark.php)） | 必做，除 ICMP 外都已更新到 v9.0 |

| 章节 | 实践 |
|---|---|
| 第 1–2 章：概述、应用层（HTTP/3、DNS、视频流、CDN） | Wireshark：HTTP、DNS |
| 第 3 章：运输层（TCP、拥塞控制、UDP、QUIC） | Wireshark：TCP、UDP |
| 第 4–5 章：网络层（IP、NAT、路由） | Wireshark：IP、NAT、DHCP |
| 第 6 章：链路层与局域网；第 8 章：网络安全（TLS） | Wireshark：Ethernet/ARP、TLS |
| 实践项目 | 用 Python asyncio 写一个图片推理服务（接收图片、返回检测结果），对比 HTTP 与 gRPC 的延迟 |

RTSP / RTP 和视频编码放在阶段 5 的[视频编解码](#视频编解码与流媒体)。

**检验**：能用 Wireshark 抓到完整的 TCP 三次握手与四次挥手并逐包解释；推理服务跑通，给出 HTTP 与 gRPC 的延迟对比数据。

---

## 数学线

### 1. 一元微积分回顾

**目标**：重建导数、链式法则、积分的直觉，补上泰勒展开。链式法则是反向传播的数学本质。

| 资源 | 说明 |
|---|---|
| **3Blue1Brown《微积分的本质》**（B 站中文字幕，12 集） | 先看完，重建直觉 |
| **MIT 18.01SC Single Variable Calculus**（OCW Scholar 版） | 只看泰勒展开、线性近似相关单元，做配套习题 |
| 《高等数学》（同济版）上册 / 《普林斯顿微积分读本》（*The Calculus Lifesaver*，Adrian Banner） | 查漏补缺，只做基础题 |

| 内容 | 必须掌握 | 可以跳过 |
|---|---|---|
| 3Blue1Brown 全集 | 导数、积分的几何直觉 | ε-δ 严格定义 |
| **泰勒展开**；指数与对数函数 | `eˣ`、`ln(1+x)` 的展开；用泰勒理解线性近似 | 余项的各种形式 |
| 积分快速复习；反常积分 | 换元、分部积分；`∫e^(-x²)dx` 的意义（为正态分布做准备） | 复杂积分技巧、级数敛散性判别 |

**检验**：能手推 `sigmoid(x)` 的导数，并证明它等于 `σ(x)(1-σ(x))`；能用泰勒展开解释“梯度下降就是在用一阶线性近似”。

### 2. 多元微积分

**目标**：掌握雅可比矩阵、海森矩阵、多元链式法则、拉格朗日乘子法。这是理解深度学习优化和反向传播的直接基础。

| 资源 | 说明 |
|---|---|
| **Khan Academy Multivariable Calculus**（主要由 3Blue1Brown 作者 Grant Sanderson 制作） | 直观、可视化，**首选** |
| MIT 18.02SC Multivariable Calculus（OCW Scholar 版） | 需要更多练习时使用 |
| 《高等数学》（同济版）下册：多元函数微分学、重积分 | 习题来源 |

| 内容 | 必须掌握 | 可以跳过 |
|---|---|---|
| 偏导数、梯度、方向导数、**多元链式法则**、雅可比矩阵 | 能画计算图并按链式法则求导 | — |
| 海森矩阵、多元极值、**拉格朗日乘子法** | 带约束优化的思路（SVM 会用到） | 二阶充分条件的严格证明 |
| 二重积分、变量替换 | 二重积分的含义（为联合概率分布做准备） | 三重积分、曲线/曲面积分、格林/斯托克斯公式 |

**检验**：能对 `L = (wx + b - y)²` 分别求 `w`、`b` 的偏导；能在纸上画出一个两层网络的计算图并手推反向传播。

### 3. 线性代数

**目标**：系统重建线性代数，重点是几何直觉和矩阵分解，而不是行列式计算。这是深度学习最重要的数学。

| 资源 | 说明 |
|---|---|
| **3Blue1Brown《线性代数的本质》**（B 站中文字幕，16 集） | 第一周看完 |
| **MIT 18.06SC Linear Algebra（Gilbert Strang）** | 线性代数最经典的公开课，OCW Scholar 版（[课程页](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/)标 Fall 2011），**完整学习**；讲课录像摄于 1999 年秋，另有助教习题课视频，带习题与答案 |
| **教材：《Introduction to Linear Algebra》（Strang, 5th ed, 2016）** | 18.06SC 各讲指定的是第 4、5 版的节号，标第 4 版节号的讲次按内容对照第 5 版阅读 |
| 宋浩《线性代数》（B 站，可选） | 需要中文讲解时使用 |

| 顺序 | 18.06 内容 | 与 ML 的联系 |
|---|---|---|
| 1 | 3Blue1Brown 全集；向量、线性组合、矩阵乘法的几何意义 | 一层全连接网络 = 一次线性变换 |
| 2 | 线性方程组、消元法、LU 分解、逆矩阵 | — |
| 3 | 向量空间、列空间、零空间 | — |
| 4 | **秩**、四个基本子空间 | 低秩近似、LoRA |
| 5 | 正交性、**投影**、**最小二乘** | 线性回归的闭式解 |
| 6 | 行列式（只学含义和基本性质）、**特征值与特征向量** | — |
| 7 | 对角化、对称矩阵、**正定矩阵** | 协方差矩阵、海森矩阵 |
| 8 | **奇异值分解（SVD）** | PCA、模型压缩 |
| 9 | 线性变换、伪逆；条件数 | 数值稳定性 |
| 10 | 复习；用 NumPy 实现 PCA 并对图像数据集降维 | — |

**检验**：能解释为什么 PCA 等价于对协方差矩阵做特征分解；能用 SVD 对一张图片做低秩压缩，并解释保留的奇异值个数与图像质量的关系。

### 4. 概率论

**目标**：系统学习概率论，这是理解机器学习“为什么这样设计损失函数”的关键。

| 资源 | 说明 |
|---|---|
| **Harvard Stat 110（Joe Blitzstein）** | YouTube / B 站公开课，34 讲，最好的概率论入门课之一 |
| **教材：《Introduction to Probability》（Blitzstein & Hwang, 2nd ed）** | 官方免费 PDF（[probabilitybook.net](http://probabilitybook.net/)），做每章部分习题 |
| 《概率论与数理统计》（陈希孺） | 中文经典参照 |

| 顺序 | 内容 |
|---|---|
| 1 | 计数、概率公理、**条件概率与贝叶斯公式** |
| 2 | 离散随机变量：伯努利、二项、几何、泊松分布；期望与方差 |
| 3 | 连续随机变量：均匀、指数、**正态分布** |
| 4 | **联合分布**、边缘分布、协方差与相关、**多元正态分布** |
| 5 | 大数定律、**中心极限定理** |
| 6 | 条件期望、马尔可夫链初步 |

**检验**：能从“假设噪声服从正态分布”推导出 MSE 损失；从“假设标签服从伯努利分布”推导出交叉熵损失。

### 5. 矩阵微积分、优化与统计推断

| 资源 | 说明 |
|---|---|
| **《Mathematics for Machine Learning》**（Deisenroth 等，免费 PDF） | 第 5 章向量微积分、第 6 章概率与分布、第 7 章连续优化、第 8 章模型与数据（When Models Meet Data） |
| 《The Matrix Calculus You Need for Deep Learning》（Parr & Howard，免费，[arXiv:1802.01528](https://arxiv.org/abs/1802.01528)） | 短文，专攻反向传播所需的矩阵求导 |
| 《统计学完全教程》（*All of Statistics*，Wasserman）相关章节 | 统计推断参考 |

| 顺序 | 内容 |
|---|---|
| 1 | 矩阵微积分：向量对向量求导、雅可比矩阵在神经网络中的形式 |
| 2 | 优化：梯度下降、凸函数、凸优化基本概念、动量、Adam 的数学含义 |
| 3 | 统计推断：**最大似然估计（MLE）**、**最大后验估计（MAP）**、正则化的贝叶斯解释 |
| 4 | 偏差-方差、假设检验与置信区间（理解实验结果是否显著） |

**检验**：能推导 Softmax + 交叉熵的梯度为 `ŷ - y`；能解释 L2 正则化等价于给参数加高斯先验。

### 不学什么

| 内容 | 结论 | 理由 |
|---|---|---|
| 常微分方程 / 偏微分方程 | **不学** | 对 CV 部署、系统和主流 DL 几乎用不到。若以后研究扩散模型的 SDE/ODE 理论，再针对性回顾 |
| 传统数值方法（差分格式、有限元等） | **不学** | 与目标无关 |
| 数值计算中与 DL 相关的部分 | **穿插学习** | 浮点表示与舍入误差（CS:APP 第 2 章）、数值稳定性（log-sum-exp、Softmax 溢出，阶段 4 遇到时学）、条件数（线性代数第 9 项） |
| 实分析、测度论 | **不学** | 仅研究理论 ML 才需要 |

---

## 经典机器学习

| 资源 | 说明 |
|---|---|
| **Stanford CS229（Andrew Ng，2018 版视频）** | 推导较多，学完数学线 1–5 后数学已经足够 |
| 《An Introduction to Statistical Learning: with Applications in Python》（ISLP，免费，[statlearning.com](https://www.statlearning.com/)） | 统计视角，好读，适合先读 |
| 《机器学习方法（第 2 版）》（李航，清华大学出版社，2025） | 《统计学习方法》的扩展版，监督、无监督部分推导紧凑，另有深度学习、强化学习篇 |
| 《模式识别与机器学习》（*Pattern Recognition and Machine Learning*，Bishop，可选） | 贝叶斯视角的深入参考 |

重点：线性/逻辑回归、广义线性模型、SVM 与核方法、决策树与集成（XGBoost）、EM 与高斯混合、PCA、交叉验证。

**检验**：不用 sklearn，用 NumPy 实现逻辑回归和 k-means。

---

## 阶段 4：深度学习从零实现

**目标**：从“会用模型”到“能从零实现”。此时数学已重建完毕，可以真正读懂每一步推导。

| 资源 | 说明 |
|---|---|
| **Andrej Karpathy《Neural Networks: Zero to Hero》** | 从手写自动微分到手写 GPT，最推荐 |
| **Stanford CS231n** | CV 方向最经典课程。写作时可看 Spring 2025 的公开录像（Stanford Online YouTube，18 讲），做 Spring 2026 的 3 个作业（[作业页](https://cs231n.stanford.edu/assignments.html)） |
| 《动手学深度学习》（d2l.ai，李沐） | 中英双语带代码，作为查阅 |
| **《Understanding Deep Learning》（Simon Prince, 2023，免费 PDF）** | 最清晰的现代深度学习教材 |
| 《深度学习：基础与概念》（*Deep Learning: Foundations and Concepts*，Bishop & Bishop，2024） | 数学严谨的深入参考 |

| 顺序 | 内容 |
|---|---|
| 1 | Karpathy：micrograd、makemore 系列 |
| 2 | CS231n 作业 1–3：A1 kNN、softmax、全连接网络；A2 BN、dropout、CNN、RNN 图像描述；A3 Transformer 图像描述、自监督、扩散模型、CLIP/DINO（先 NumPy 手写，再用 PyTorch） |
| 3 | Karpathy：从零构建 GPT；读 *Attention Is All You Need* |
| 4 | 论文复现：ResNet → ViT → DETR（简化版）；精读 YOLO（Ultralytics）与 RF-DETR 源码 |

**检验**：不看参考，用 NumPy 写出带反向传播的两层卷积网络并通过梯度检查；能逐模块讲清 DETR 的前向过程。

---

## 阶段 5：工程语言与 AI 系统

职业价值最高的阶段。前两块补部署代码需要的语言基础，后面进入 GPU、CUDA 和推理部署。数学线学完阶段 4 后并入这里。

### 现代 C++ 与 CMake

TensorRT 插件、部署 SDK 和毕业项目基本都用 C++ 写。

| 资源 | 说明 |
|---|---|
| **learncpp.com**（免费） | 系统学习现代 C++ 的主线 |
| 《C++ 之旅》（*A Tour of C++*，Stroustrup，第 3 版） | 薄，适合有 C 基础的人快速建立全貌 |
| 《Effective Modern C++（中文版）》（Scott Meyers） | 挑条目读：智能指针、移动语义、lambda |
| CMake 官方教程（CMake Tutorial） | 项目组织、依赖查找、交叉编译基础 |

**实践**：用 C++17 重写阶段 0 的图片工具（RAII、智能指针、移动语义、模板），用 CMake 组织并接入 OpenCV；写一个用 ONNX Runtime 跑 YOLO 推理的 C++ 封装类。

### Python 机制与 pybind11

| 资源 | 说明 |
|---|---|
| 《流畅的 Python》（*Fluent Python*，Luciano Ramalho，第 2 版） | 重点读数据模型、迭代器与生成器、并发与 asyncio 相关章节 |
| Python 官方文档：`threading`、`multiprocessing`、GIL 相关说明 | 理解 DataLoader 的多进程和共享内存 |
| pybind11 官方文档 | 把 C++ 代码暴露给 Python |

**实践**：用 pybind11 把 C++ 预处理函数封装给 Python 调用，与 NumPy 版本对比性能；分析 DataLoader `num_workers` 与 GIL、共享内存的关系。

### 深度学习系统：CMU 10-414/714

| 资源 | 说明 |
|---|---|
| **CMU 10-414/714 Deep Learning Systems**（[dlsyscourse.org](https://dlsyscourse.org/)） | 先修：15-213（即阶段 1）、线性代数、微积分与概率、Python 和 C++、机器学习基础；HW0 用来自测先修。从零实现类 PyTorch 框架 Needle。课件、2022 年 YouTube 录像、GitHub 作业仓库都公开 |

作业 HW0–HW4：softmax 回归 → 自动微分 → 网络模块与优化器 → NDArray 的 CPU/CUDA 后端 → 卷积、RNN 等。**自学没有在线评测**（mugrade 账号只发给 CMU 学生），只能在本地跑测试。

### CUDA 编程

| 资源 | 说明 |
|---|---|
| **《Programming Massively Parallel Processors》5th ed** | CUDA 编程标准教材，读第 1–6 章；实践对应选读第 7 章卷积、第 10 章归约、第 23 章矩阵乘法进阶优化（第 5 版新增） |
| NVIDIA CUDA C++ Programming Guide | 备查 |
| GPU MODE 社区讲座（YouTube） | CUDA、Triton、性能分析实战 |

**实践**：手写 CUDA kernel：向量加、矩阵乘（朴素 → tiled）、卷积、归约。

### 量化与剪枝

| 资源 | 说明 |
|---|---|
| **MIT 6.5940 TinyML and Efficient AI Computing**（韩松） | 原名 TinyML and Efficient Deep Learning Computing；Fall 2024 的全部录像已公开（[课程页](https://hanlab.mit.edu/courses/2024-fall-65940)） |

**实践**：学剪枝、量化、蒸馏；对 YOLO 做 PTQ / QAT INT8 量化。

### ONNX、TensorRT 与性能分析

ONNX 图结构、TensorRT（层融合、精度校准、插件）、Nsight Systems / Nsight Compute。

### 视频编解码与流媒体

毕业项目要从 RTSP 拉流并用 GPU 硬解码。

| 资源 | 说明 |
|---|---|
| leandromoreira/digital_video_introduction（GitHub） | 视频编码入门：I/P/B 帧、GOP、H.264/H.265 的基本原理 |
| leandromoreira/ffmpeg-libav-tutorial（GitHub） | FFmpeg libav* API 入门 |
| FFmpeg 官方文档 | 命令行与 API 备查 |
| NVIDIA Video Codec SDK 文档 | NVDEC 硬件解码 |

另补 RTSP / RTP / WebRTC 基础。

**实践**：用 FFmpeg + NVDEC 解码一路 RTSP 流，统计解码延迟和 GPU 占用。

### 参考书

《AI 工程：大模型应用开发实战》（*AI Engineering*）/《机器学习系统设计》（*Designing Machine Learning Systems*）（Chip Huyen）：生产级 ML 系统工程视角，选读。

**检验**：C++ 推理封装类能跑通 YOLO；pybind11 版预处理给出性能对比；dlsys HW0–HW4 本地测试全部通过；手写 tiled GEMM 达到 cuBLAS 30% 以上性能；独立把新检测模型转成 TensorRT INT8 并验证精度损失；NVDEC 解码 RTSP 流跑通。

---

## 毕业项目：端到端多路视频分析系统

**需求**：接入 4–8 路 RTSP 摄像头，实时目标检测，结果通过 gRPC 推送，端到端延迟 < 100ms。

| 模块 | 用到的知识 |
|---|---|
| RTSP 拉流 + 硬件解码（NVDEC） | 网络、视频编解码 |
| 多路流调度、帧队列、背压控制 | 操作系统（线程、锁、生产者-消费者）、现代 C++ |
| CUDA 预处理 kernel | CUDA、存储层次 |
| TensorRT INT8 推理 + 动态 batch | 量化、推理部署 |
| gRPC 结果推送 | 网络（HTTP/2、TCP） |
| 性能分析报告：火焰图 + Nsight 时间线 | CS:APP 第 5、6 章、《性能之巅》 |
| 容器化部署 + 资源限制 | 操作系统（cgroup、命名空间） |

**交付物**：公开的 GitHub 仓库 + 技术博客，讲清每一处优化的原理和前后数据对比。

---

## 学习方法

1. **数学三步法**：先看 3Blue1Brown 建立直觉 → 再听正式课程 → 最后做题。做题时每道题都用 NumPy / SymPy 验证一遍，把“数学”和“代码”绑在一起。
2. **数学别陷进去**：某道题卡住超过 30 分钟就看答案，标记后继续。
3. **Lab 卡住的处理顺序**：自己想 1 小时 → 查课程论坛 / 教材 → 让 AI 解释概念（不要代码）→ 写下思路后再看参考实现。
4. **费曼输出**：每学完一章，用一页纸写给“半年前的自己”看，写成本站的笔记。

## 之后的可选方向

| 方向 | 资源 | 说明 |
|---|---|---|
| 网络进阶 | Stanford CS144 | 用 C++23 实现 TCP，起始代码自 Fall 2026 起是 Imp（此前几期是 Minnow） |
| ML 系统进阶 | CMU 15-442/642 Machine Learning Systems（[mlsyscourse.org](https://mlsyscourse.org/)） | 讲师 Tianqi Chen、Zhihao Jia；覆盖 ML 编译器、LLM serving、MoE |
| 体系结构 | UC Berkeley CS61C；《计算机组成与设计：硬件/软件接口》RISC-V 版（*Computer Organization and Design RISC-V Edition*，Patterson & Hennessy） | — |
| 线性代数进阶 | MIT 18.065；《线性代数与数据学习》（*Linear Algebra and Learning from Data*，Strang） | 专讲线性代数在 ML 中的应用 |
| 优化理论 | Stanford EE364a；《凸优化》（*Convex Optimization*，Boyd & Vandenberghe）前 5 章 | — |
| 数据结构与算法 | — | 求职前再补 |

## 导航与社区

- **csdiy.wiki**（CS 自学指南）：国内最全的 CS 公开课自学导航
- B 站：上述大部分课程都有中文字幕版
- GPU MODE（Discord / YouTube）：CUDA 与 ML 系统社区
