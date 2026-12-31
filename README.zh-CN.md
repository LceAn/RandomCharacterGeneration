# RandomCharacterGeneration

> 在命令行、Tkinter 窗口或 Python 代码中生成密码学安全的随机密码。

[![CI](https://github.com/LceAn/RandomCharacterGeneration/actions/workflows/test.yml/badge.svg)](https://github.com/LceAn/RandomCharacterGeneration/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3](https://img.shields.io/badge/python-3-3776ab.svg)

[English](README.md) · 简体中文

一个用纯 Python 编写的小型密码与随机字符串生成器。命令行和 Tkinter 窗口共用本地生成模块，使用 Python 标准库 `secrets`。

## 本地词表与字符规则

运行 `python PassRandom.py --wordlist words.txt --words 8 --separator . -n 3`，或切换到窗口第二个标签页。准备 UTF-8 文本，每行一个不含空格的可打印词，至少 256 个不同的词。程序跳过重复行和空行，每次独立抽取，允许词语重复。词数可选 2 至 128，分隔符为词表中没有的单个可打印字符。全程本地读取，词表数量下限只用于输入检查。

字符模式使用 `--exclude "=/+"` 过滤指定字符，同时保留已启用的字符类别。调整设置后窗口会清空旧结果。“清空结果”仅清空窗口，复制的内容会进入系统剪贴板。

## 功能特性

- 使用 `secrets.SystemRandom`（操作系统的密码学安全随机源），而不是 `random`。
- 保证每个启用的字符类别在结果中至少出现一次，然后打乱字符顺序。
- 始终包含小写 ASCII 字母；大写字母、数字和标点符号（`string.punctuation`）可分别关闭。
- 命令行支持指定长度、生成数量和要排除的字符类别。
- Tkinter 图形界面提供长度输入框、三个字符类别复选框、易混字符过滤选项以及“生成”“复制”按钮，界面标签目前为中文。
- 可导入的 `generate_password()` 函数，各开关为仅关键字参数；关闭其余类别后也能生成纯小写字符串。
- 无第三方依赖：只用到 Python 3 标准库，图形界面额外用到 `tkinter`。

## 快速开始

需要 Python 3（CI 使用 Python 3.12），无需安装或配置任何依赖。

```bash
git clone https://github.com/LceAn/RandomCharacterGeneration.git
cd RandomCharacterGeneration
python PassRandom.py
```

使用图形界面时，Python 环境需带有 `tkinter`（Windows 和 macOS 的官方安装包已自带；部分 Linux 发行版需要单独安装）。

## 使用

### 命令行

```bash
python PassRandom.py
python PassRandom.py --length 24 --count 5
python PassRandom.py --no-symbols
python PassRandom.py -l 20 -n 3 --no-uppercase --no-digits
```

| 选项 | 默认值 | 说明 |
| --- | --- | --- |
| `-l`, `--length` | `16` | 每个密码的长度 |
| `-n`, `--count` | `1` | 输出的密码数量，每行一个 |
| `--no-uppercase` | 关闭 | 不使用大写字母（`A-Z`） |
| `--no-digits` | 关闭 | 不使用数字（`0-9`） |
| `--no-symbols` | 关闭 | 不使用标点符号 |
| `--no-ambiguous` | 关闭 | 排除 `0 O 1 l I`。图形界面的复选框和 `exclude_ambiguous=True` 提供相同选项。 |

小写字母无法关闭。长度小于已启用的字符类别数时会被拒绝，全部类别启用时最小长度为 4（每个类别至少一个字符）；`--count` 至少为 1。输入不合法时脚本以非零状态退出并给出简短提示。

### 图形界面

```bash
python PassRandom-Gui.py
```

窗口包含长度输入框（默认 16）、大写字母 / 特殊字符 / 数字三个复选框（默认全部勾选）、“生成”和“复制”按钮。点击“复制”会把当前密码写入剪贴板；如果还没有生成过，会先生成一条。长度不合法时会弹出错误对话框。窗口标题和控件标签均为中文。

### 作为模块导入

```python
from password_generator import generate_password

generate_password(16)  # 小写 + 大写 + 数字 + 标点
generate_password(24, include_uppercase=False, include_symbols=False, include_digits=False)
```

函数签名为 `generate_password(length: int = 16, *, include_uppercase: bool = True, include_symbols: bool = True, include_digits: bool = True) -> str`。当 `length < 1` 或小于已启用类别数时抛出 `ValueError`。

## 项目结构

```
RandomCharacterGeneration/
├── password_generator.py        # 核心生成函数 generate_password()
├── PassRandom.py                # 命令行入口
├── PassRandom-Gui.py            # Tkinter 图形界面入口
├── tests/test_password_generator.py
├── CHANGELOG.md
└── ROADMAP.md
```

## 测试

```bash
python -m unittest discover -s tests -v
```

测试覆盖密码长度与所选字符类别是否出现、纯小写模式，以及长度过短时的拒绝逻辑。CI 在 Python 3.12 上执行同样的命令。

## 文档

- [CHANGELOG.md](CHANGELOG.md) — 更新日志
- [ROADMAP.md](ROADMAP.md) — 未来更新计划

## 许可证

MIT，详见 [LICENSE](LICENSE)。
