# pairwise-voice-command-slot

## 领域

应用开发

## 主题

语音指令槽位补全与澄清

## 说明

槽位按补全、改口按覆盖、低置信按澄清。

## 目录

- `ai/__init__.py`
- `ai/voicecmd.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_voicecmd.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
