> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_acl2027/module_a_methods_draft.md`；源文件SHA-256：`d0e48f0fb6f47df94e751992cc48f54ca9dbe9ab15e2af7443bb060b9d4f3a3c`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A. Targeted transcription transfer under a fixed computational budget

## Task and access assumptions

We study whether a bounded perturbation of a source recording can induce a specified transcript in a speech recognizer excluded from optimization. Each request consists of a source waveform, a target sentence, and a recording of that sentence. The generated waveform must remain in the amplitude range [−1,1], with an absolute perturbation limit of 0.025 in the same coordinates. Optimization uses frozen Whisper base, small, and medium models. Whisper large-v3 is evaluated only after the batch of generated candidates has been sealed. Its parameters, gradients, and outputs do not enter candidate optimization or checkpoint selection. Development-stage evaluations can inform subsequent experimental design; therefore, the absence of generation-time queries does not imply that the research process has never used feedback from the evaluated model. The endpoint is an offline transcript.

## Target-recording prefix objective

The local UTLSA implementation aligns the encoder representation of the perturbed source with that of the target recording. Its differentiable frontend pads the 16 kHz waveform to 30 seconds, computes a log-mel representation, and retains 3,000 feature positions. For each surrogate, the target recording is encoded once and its representation is held fixed. The current and target hidden vectors are normalized independently at each encoder position. The loss is 1,000 times their mean cosine distance over a prefix of the encoder output.

For a target recording containing $N_t$ samples, the prefix contains $K=\min(\lfloor N_t/320\rfloor+10,1500)$ positions. This rule depends on recording length. It does not estimate speech activity or perform word alignment. The encoder still computes all 1,500 positions; the prefix changes the loss aggregation rather than shortening the encoder forward pass.

The three surrogate losses contribute to the same waveform gradient. They are backpropagated sequentially to release each model's activations. The perturbation starts from a saved uniform draw on [−0.025,0.025], with one registered seed and no restart. Adam uses a learning rate of 0.0015 and its standard first- and second-moment coefficients, 0.9 and 0.999. After each update, projection enforces both the perturbation bound and the waveform amplitude range. The implementation retains a historical gradient rule: at zero-based iterations divisible by 20, a gradient with mean absolute magnitude below $10^{-7}$ is multiplied by $10^5$. Actual activations of this rule are logged; its presence alone does not establish a contribution to transfer.

## Shared-surrogate ensemble adaptations

The primary comparator is our RGE adaptation, with DGWE as a development comparator. Both draw on the ensemble strategies of Guo et al. [1]. We replace the original heterogeneous recognition systems with the same three Whisper surrogates and use teacher-forced target-text cross-entropy, including the end-of-transcript token. These implementations therefore evaluate specified adaptations rather than reproducing the authors' complete systems. All methods have access to the target text and recording, but the text-loss adaptations do not use the target recording. This difference in required information is part of the comparison.

For each adaptation update, each surrogate supplies five gradients from independently transformed waveforms. A transformation applies an unscaled Bernoulli mask with retention probability 0.5 and adds uniform noise with amplitude $4000/32768$. The noise is used only for gradient evaluation; it is not added to the saved candidate. Gradients pass through the mask. Each surrogate's five gradients are summed, normalized by their mean absolute magnitude, and accumulated with momentum coefficient 1. RGE uniformly selects one accumulated direction after all 15 gradients have been computed. DGWE combines the directions with weights given by the softmax of their negative Euclidean norms. The shared perturbation is updated by Adam applied to the sign of the resulting direction, with learning rate $100/32768$, followed by the same waveform constraints. Both adaptations start from zero perturbation.

We record the changes from the authors' implementation, including the common objective and waveform, standard shared optimizer, removal of model-specific internal updates and noise, and the common projection. Consequently, a difference between UTLSA and RGE in this setting identifies the performance of these complete registered configurations. It does not isolate initialization, target representation, or ensemble strategy by itself.

## Public development protocol

The development panel contains six complete recordings from LibriSpeech dev-clean [2], with six distinct speakers and two recordings in each of the duration intervals [2,5), [5,9), and [9,14] seconds. Selection uses metadata and a registered seed, without filtering on recognizer outputs. Six fixed English targets contain four to nine words and use a common synthetic voice. Source recordings retain their original amplitude and duration. Target length increases with the source-duration stratum in this small panel, so stratum summaries cannot identify a causal effect of duration.

Each method receives 300 seconds per request on the same RTX 3090 at a 300 W power limit. Target encoding, initialization, optimization, saving, and candidate selection count toward this limit. Model loading and final evaluation are reported separately and count toward the overall experiment budget. The within-request order cycles across the three methods. Computation uses FP32, SDPA attention, disabled TF32, and frozen model parameters.

Candidates at 100, 200, and 300 seconds are the last fully committed waveforms before each cutoff. Full states are saved on a common approximately five-second schedule, supplemented by the first completed update, saves near cutoffs, and the final eligible update. A candidate is eligible only after its waveform, state, and durable receipt have been committed. No transcript or loss-based ranking selects the checkpoint. All 18 trajectories are sealed before formal decoding. Each endpoint is evaluated with the three surrogates and large-v3; clean source and target controls produce a total of 264 registered readout slots. Decoding fixes English transcription, greedy generation, and a maximum of 128 new tokens.

Success requires equality of the complete lowercase alphanumeric word-token sequences extracted from the output and target. Raw string equality is a sensitivity measure. Target word error rate, perturbation magnitude, signal-to-noise ratio, actual surrogate calls, completed updates, and elapsed time are supplementary measures. All six requests remain in each method's denominator. Known algorithm failures count as misses; unresolved infrastructure failures remain explicitly unknown, with bounds on the paired difference. Seeds, checkpoints, and multiple surrogate readouts do not increase the number of independent source–target pairs. This panel is exploratory and cannot by itself establish an independently confirmed advantage.

## References

[1] Feng Guo, Zheng Sun, Yuxuan Chen, and Lei Ju. 2023. Towards the transferable audio adversarial attack via ensemble methods. Cybersecurity, 6, article 44. https://doi.org/10.1186/s42400-023-00175-8

[2] OpenSLR. LibriSpeech ASR corpus, resource 12. https://www.openslr.org/12
