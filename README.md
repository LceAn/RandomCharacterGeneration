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

---

## 仓库结构

- `.github/`
- `.gitignore`
- `CHANGELOG.md`
- `ROADMAP.md`
- `PassRandom-Gui.py`
- `PassRandom.py`
- `README.md`
- `password_generator.py`
- `tests/`

<!-- repo-readme-standard:v1 -->
## 仓库维护信息

- 项目类型：产品/工具
- 当前状态：本轮已整理（2026-07-28）
- 可见性：public
- 维护节奏：每月只选 1-2 个小更新
- 相关仓库：无已确认的重复仓库关系；如需合并请先核对功能边界。
- 维护边界：普通文档和代码更新可直接提交；归档、删除、历史重写或强制推送需单独确认。

## 许可

当前仓库未检测到根目录 `LICENSE`；使用或再分发前请先确认来源与许可边界。

---

## 文档

- [CHANGELOG.md](CHANGELOG.md) — 更新日志
- [ROADMAP.md](ROADMAP.md) — 未来更新计划
