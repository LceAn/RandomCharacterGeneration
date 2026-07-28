# RandomCharacterGeneration

使用 Python 标准库生成强密码，提供命令行和 Tkinter 图形界面两个入口。

生成器使用 `secrets.SystemRandom`，适合生成密码和其他需要密码学安全随机数的字符串。启用的字符类别都会至少出现一次。

## 命令行

```bash
python PassRandom.py
python PassRandom.py --length 24 --count 5
python PassRandom.py --no-symbols
```

## 图形界面

```bash
python PassRandom-Gui.py
```

## 测试

```bash
python -m unittest discover -s tests -v
```

项目只使用 Python 标准库，不需要额外安装依赖。
