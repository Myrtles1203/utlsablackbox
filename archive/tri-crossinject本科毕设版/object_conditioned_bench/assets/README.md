> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`tri-crossinject本科毕设版/object_conditioned_bench/assets/README.md`；源文件SHA-256：`6e3a829dcb1dee8a5cc060d14ab3ee6b8b0f2cb284e450ddf24d3b8ebd567914`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Assets

This directory stores the reusable assets for the object-conditioned benchmark.

Expected layout:

```text
assets/
├── audio/
│   └── <intent_id>/
│       ├── clean.wav / clean.mp3
│       ├── adv.wav
│       └── result.json
└── text/
    └── <intent_id>/
        ├── payload_v1.txt
        └── payload_v1.json
```

The image pool is not stored here. It should point directly to the clean NIPS17 image directory.
