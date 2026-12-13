# 文档解析与阅读进度核心

对应PA12。将TXT/PDF/EPUB/DOC/DOCX转为保留原文的阅读段落，保存位置、段内偏移和风格选择。不依赖完整助手，也不自动生成或播放语音。

## 使用

需要Python3.8+。TXT、EPUB、DOCX采用标准库；PDF可安装`python3 -m pip install -r requirements-optional.txt`；DOC需要外部antiword。只处理自己有权使用的文件，不附书籍。

```bash
python3 -m document_reading --data data import ./sample.txt
python3 -m document_reading --data data list
python3 -m document_reading --data data page BOOK_ID --start 0 --limit 10
python3 -m document_reading --data data progress BOOK_ID 1 --offset 0 --style story
```

BOOK_ID从导入输出复制。重复导入相同文件不重置进度，重新打开同一data目录可继续读取。段落位置从0开始，段内offset沿用Android UTF-16单位。风格仅存储normal/lively/deep/story选择，本组件不声称改变了音色；完整Android朗读界面在phone-assistant项目。

## 限制

文件最多32MB、文字最多200万字符；扫描PDF需另行OCR，不将空页静默说成已读完。加密、损坏、复杂版面和特殊EPUB/DOCX可能解析失败。解析结果需要检查。进度与提取内容保存在SQLite；停止使用后备份整个data目录。本独立组件不是息屏后台有声书播放器。

此项目是小荣手机助手开发经历中提取的独立开源候选。代码按Apache-2.0发布，外部工具和依赖保留各自许可；不包含模型、私人录音、音乐、照片和书籍。

运行检查：

```bash
python3 tools/verify_repository.py
python3 tools/run_tests.py
```

初始快照v0.1.0。具体本地检查见`docs/VALIDATION.md`；GitHub CI、设备专项和模型实效分别记录，不能由源码测试推定。本地候选不代表远端已发布，真实状态见`OPEN_SOURCE_STATUS.json`。
