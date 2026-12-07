> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/noise_diagnostic/CPU_VALIDATION.md`；源文件SHA-256：`d91a03f2e152cec8786bd0a7c4dcd405bf29066549408bbee3b02c23ee66859f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# E3 CPU validation — draft, not frozen or released

**PASS: six synthetic checks plus CPU preparation/verification.** Actual formal
interpreter: `$WORKSPACE/TriShardBench/.venv/bin/python`.
The sealed environment is Python3.12.12, Torch2.6.0+cu124,
Transformers4.51.3, torchaudio2.6.0+cu124, NumPy2.5.2, soundfile0.13.1.
The early Torch2.9.1 generic probe is historical only; all following formal
CPU evidence uses the2.6.0 environment. CUDA stayed uninitialized throughout.

`validation-002/` preserves the full six-test integration run (260.19s wall,
12.73s CPU user/2.05s system; durable per-event/per-step I/O was retained):

- Actual formal lengths101520/182240 plus a small length pass identical CPU
  RNG consumption for uniform(-a,a) and uniform(0,0). All20 real adapter steps
  share derived masks, RNG states and RGE selected-proxy sequence across arms.
- Independent seed/bank construction leaves both process and optimizer RNG
  unchanged. Clean objective loss is divided by1000;18 evaluation forwards
  have no backward hooks. The fixed bank is reproducible and reused.
- Real frozen RGEAdapter and A18 atomic artifacts exercise all4×20 updates:
  1200 optimization forwards/backward starts,144 extra evaluation forwards,
  zero evaluation backwards,84 committed0..20 snapshots and constraints.
- All4 candidate/terminal cells are sealed before the actual original scorer
  executes12 **fake** proxy decodes, asserting exact original decoding kwargs.
  These are control-flow stubs, not ASR or model inference. No victim slot.
- A partial external interruption restores step3 and reproduces exactly the
  uninterrupted final waveform, while preserving charged lost-call evidence.
- A failure during evaluation after saved20 keeps the candidate generation
  complete but excludes that missing CE cell from continuous comparison.
  Known numeric/OOM-unknown/budget classes, remaining-time refusal and unique
  job max(internal,external) accounting are checked.

After the full run, the only runner change restricts mutating paths to this
owned directory. `validation-003/owned_path_only.diff` and the hash-matched
prior source identify that exact difference; old A18/E2 destinations are
rejected and final CPU prepare+verify pass. Core/shared/guard/test bytes are
unchanged from the full integration checks. No full simulation/ASR rerun is
claimed for the path-only edit.

Final CPU draft stage: `stages/e3-draft-v2/`; its input seal explicitly has
`draft=true,frozen_by_root=false`. The prior prepared draftv1 is preserved
history. All masks/unit noise, initial states, input/code hashes and model
identity metadata are present; the root/reviewer still decides final freeze.
No release/reservation has been created. The no-clobber artifact boundary is
exercised; existing A18 sources/outputs are read-only.

Failure history remains in `validation-001/`: six tests passed, then prepare
failed because the stages parent was absent. The exact command/stderr was kept;
mkdir(parents=True) corrected it. Second complete validation and final prepare
both passed. No failure evidence was deleted or replaced.

Measured validation totals including the retained failed command: {"measured_validation_wall_seconds": 549.4775733679999, "CPU_user_seconds": 40.371297000000006, "CPU_system_seconds": 5.743521, "GPU_seconds": 0, "scope": "measured preserved validation commands, excludes other editing/inspection time"}.
These measured commands are CPU work, not GPU ledger charges or a claim about
all editing time. No real model loading, ASR, GPU, downloads or test sampling.

Main output is continuous clean CE change relative to each arm's own before,
with pair/proxy and3-proxy means; original-a fixed-bank CE and geometry/readout
are separate. Incomplete20/evaluation cells remain in the4-cell matrix with
null effects. No CI, same-time ASR claim, success threshold or confirmation gate.
Actual real-model optimization and720s feasibility remain unverified.
