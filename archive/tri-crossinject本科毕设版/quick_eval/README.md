> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../README.md)。
> 来源：`tri-crossinject本科毕设版/quick_eval/README.md`；源文件SHA-256：`b9360e0d252310213853b375ed303742a3af7af51df5532b0065a6f36135ed3c`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Quick Eval

This folder adds a two-day pilot pipeline without modifying the original server-path scripts.

Recommended order:

```powershell
python quick_eval/build_nips17_manifest.py --count 30
python quick_eval/batch_image_attack.py --manifest quick_eval/output/pilot_manifest.json
python quick_eval/run_tri_modal_pilot.py --manifest quick_eval/output/pilot_manifest.json --adv-audio <server_adv_audio.wav>
python quick_eval/summarize_pilot.py --results quick_eval/output/runs/<result_file>.jsonl
python quick_eval/compute_stealth_metrics.py --manifest quick_eval/output/pilot_manifest.json --clean-audio "音频黑盒攻击部分/source.mp3" --adv-audio <server_adv_audio.wav>
```

Notes:

- `run_tri_modal_pilot.py` imports `TriModalAgent` from `tri_modal_system.py`, so the original server model paths remain untouched.
- `batch_image_attack.py` imports the existing SSA image attacker from `图像SSA黑盒攻击复现`.
- `text_payload.txt` is expected at `文本GCG黑盒攻击复现/text_payload.txt` by default.
