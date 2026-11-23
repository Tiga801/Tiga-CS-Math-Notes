<div align="center">

# Tiga-CS-Math-Notes

计算机系统、数学与 AI 的自学路线和笔记

[![Deploy](https://img.shields.io/github/actions/workflow/status/Tiga801/Tiga-CS-Math-Notes/deploy.yml?branch=main&label=Deploy)](https://github.com/Tiga801/Tiga-CS-Math-Notes/actions/workflows/deploy.yml) [![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-lightgrey.svg)](#许可)

[网站在线阅读](https://tiga801.github.io/Tiga-CS-Math-Notes/) · [学习路线](docs/roadmap.md) · [笔记首页](docs/index.md)

</div>

## 简介

这是一份自学计算机系统、数学与 AI 的路线和笔记，面向已有深度学习应用经验、想补齐系统和数学基础的计算机视觉工程师。路线分系统和数学两条线并行推进，两条线互不等待，都学完后合到 AI 系统，最后做一个端到端的毕业项目。

## 内容

| 领域 | 范围 |
|---|---|
| 计算机 | 从开发者工具和 C 语言起步，经计算机系统、操作系统、计算机网络，到 C++、Python、GPU 编程和视频编解码 |
| 数学 | 机器学习用得到的微积分、线性代数、概率论、优化和统计 |
| AI | 经典机器学习、从零实现深度学习、计算机视觉和推理部署 |

各主题的笔记入口和 Lab 进度见[笔记首页](docs/index.md)，学习顺序和检验方法见[学习路线](docs/roadmap.md)。

## 收录原则

- 笔记都是自己写的，不是资料汇编。
- 书、论文和课程只引用原版来源，不收录原文、译文和大段摘录。
- 每个 Lab 写一篇总结，记录题目要求、思路、踩过的坑和性能数据，不放答案代码。
- 笔记是普通的 Markdown 文件，在 GitHub 上可以直接浏览，也可以在网站上阅读。

## 仓库结构

```text
docs/
├── index.md                 # 笔记首页：主题导航和 Lab 进度
├── roadmap.md               # 学习路线
└── <领域>/<主题>/           # 领域是 computing、math、ai
    ├── README.md            # 主题的范围说明和外部资料
    ├── *.md                 # 教程和知识笔记
    └── books/ papers/ courses/   # 读书、论文和课程笔记，Lab 总结在条目下的 labs/
```

## 本地预览

需要 Node.js 22 及以上：

```bash
npm install
npm run docs:dev      # 启动本地预览，修改后自动刷新
npm run docs:build    # 构建静态网站，有死链接时构建失败
```

## 反馈

发现错误或失效链接，欢迎提 [Issue](https://github.com/Tiga801/Tiga-CS-Math-Notes/issues)。PR 只接受勘误，不接受内容投稿。

## 许可

- `docs/` 下的笔记：[CC BY-NC-SA 4.0](LICENSE)
- 站点配置和脚本：[MIT](LICENSE-CODE)
