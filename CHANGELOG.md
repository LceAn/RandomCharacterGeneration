# 更新日志

本文件记录 RandomCharacterGeneration 的重要变更，格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

## [未发布] - 2026-12-31

### 新增

- 支持本地 UTF-8 词表短语和自定义字符排除。命令行批量生成共用一份词表，桌面切换规则会清空旧结果，避免误复制。
- 命令行、图形界面和 Python 接口都可以排除 0、O、1、l、I。默认字符集保持不变，每个启用类别仍至少出现一次。

## [未发布] - 2026-08-30

### 新增
- 新增 `CHANGELOG.md` 与 `ROADMAP.md`。
- README 增加文档索引。

### 说明
- 本次为文档整理，生成器代码与测试未改动。

## 历史概要

- 2026-07-28 `fix: generate passwords with cryptographic randomness` — 随机源切换为 `secrets.SystemRandom`（密码学安全）。
- 2026-07-28 `docs: standardize README structure` — 标准化 README 结构。
- 2023-12-09 `updata v1.0` — 首个版本。
