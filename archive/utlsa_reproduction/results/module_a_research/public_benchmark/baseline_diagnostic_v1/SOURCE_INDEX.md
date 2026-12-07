> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/baseline_diagnostic_v1/SOURCE_INDEX.md`；源文件SHA-256：`c5e70c8cda96201e10cc8bac89526e7ef86b838f78a9add5a5eb33721246cc49`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Raw-source and delivery index

This task wrote only the new `public_benchmark/baseline_diagnostic_v1/` directory. Existing runner, adapter, protocols, statistics, scoring records and sealed waveforms were read only. Full per-file absolute paths, sizes and SHA256 checks are in `extraction-final/metrics.json::raw_file_provenance` (86 source files).

| Principal original path, relative to public_benchmark | SHA256 |
|---|---|
| runner/stages/dev-v1/scoring/recovery-003.json | `1be55dff1bc6c57d5818a719439986c692a13fc208a13a7d1f3fbc1e745aa88f` |
| runner/stages/dev-v1/generation/endpoint_manifest.json | `c589f0b8808d2b9dc37826434111006f5ea2286b31e81b12c72738ab980bb8c6` |
| runner/stages/dev-v1/pairs.json | `26d0c1ef96462d192638ff5f0a93a40e3b89560465e9c7a12f08744a8a76df63` |
| runner/stages/dev-v1/tokens.json | `765f7b11acf9e8cb79b0505e6083fa22fb0d577be110d52b96dcdddcd1c1b1d1` |
| rge_adapter/adapter.py | `2e697f33ca6a834493409a41c55eded523c67e1b970c65fed5ce5e13ada0e30f` |
| rge_adapter/protocol.md | `179a3467f2d93b7437972b4cdc435a92c56be92125add156cdb984c1ab753967` |
| rge_adapter/upstream/Ensenmbleattack.py | `8cc2fbbb6da9e28c31687effacda0a55e5fac1c11fe299e1184795092e5f62bf` |

Per-trajectory original files: `runner/stages/dev-v1/generation/trajectories/public-dev-0{1..6}--{rge,dgwe}/attempts/attempt-001/progress.jsonl` and `result.json`; every individual hash is in the metrics JSON. Endpoint waveform paths/hashes are tied to the original endpoint manifest and canonical rows, without selection. Source/target WAV paths are tied to pairs.json.

| Delivered file | SHA256 |
|---|---|
| REPORT.md | `9c6f8790b2cba73f016c3eba23d93ae9fc98650c7029cb0ff3d148b4194c6004` |
| extract_cpu.py | `58352ec645f2ed085dd5cbfd5cd0fa0a8e9678184becb2068d409af305d1c4ca` |
| extraction-final/metrics.json | `2557368e09d4cbf6711b24fe122a810977737bc3bde98c28160d95771d7427dc` |
| command_final.json | `72ab91a215438728f6264ff3b2d6c492922da3f971f66c0ea5ac038db18c1850` |
| cpu_validation.json | `5e74e95ce6e280c4ebd01d19a158ad8b6691676092975f97d5b883a218b74c7b` |

Final extraction whole process: .41702s wall, .38049s CPU user, .03460s system; integrity cross-check .02302s wall. No new model forwards, backwards, ASR or GPU calls. Existing 12-trajectory objective ledgers and 36 sealed waveform metrics were cross-checked against the prior formal raw-ledger report; max SNR difference 1.17e-6 dB, L∞ difference zero, RMS difference 1.80e-9.

The 2×2/20-update RGE amplitude-only comparison is an exploratory proposal only. It has not been implemented, sealed or run; no next-stage GPU reservation is implied. Clean CE would be reported as continuous per-pair/per-proxy changes with no vague pass threshold. The two pairs remain two input units.
