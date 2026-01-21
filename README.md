# Number Guessing Game (Python CLI)

这是一个基于 Python 开发的命令行数字猜谜游戏。本项目是根据 [roadmap.sh](https://roadmap.sh/projects/number-guessing-game) 的项目需求完成的，旨在练习 Python 基础语法、异常处理和逻辑控制。

## ? 游戏功能

* **多级难度设定**：提供简单、中等、困难三种模式，分别对应不同的尝试次数和数字范围。
* **动态范围提示**：程序会根据你之前的猜测结果，动态更新并提示当前的有效数字区间。
* **健壮的输入校验**：能够处理非数字输入和越界输入，确保程序不会崩溃。
* **重玩机制**：单局游戏结束后，玩家可以选择重新开始或退出。

## ?? 技术栈

* **语言**：Python 3.x
* **模块**：`random` (生成随机数), `time` (计算用时)

## ? 快速开始

### 1. 克隆仓库
```bash
git clone https://github.com/xz-bile/number-guessing-game.git
```

### 2. 进入项目目录
```bash
cd number-guessing-game
```

### 3. 运行游戏
```bash
python Number Guessing Game.py
```

## ? 项目结构

```
number-guessing-game/
├── Number Guessing Game.py
└── README.md
```

## ? 使用说明

1. 运行 `Number Guessing Game.py` 文件。
2. 根据提示选择游戏难度。
3. 猜测数字，程序会根据你的猜测给出提示。