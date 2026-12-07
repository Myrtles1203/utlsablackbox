> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism_extension/combined_development.md`；源文件SHA-256：`fa0fb3692a2cb764220fe50396bccd1c37d81dc42c00c2130eeb8fb705f4f109`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Five-pair descriptive development results

Descriptive aggregation of two sequential development rounds on five previously seen pairs. Ten cells per arm are five pair units with two seeds, not ten independent pairs. The extension was chosen after viewing the first round. No confidence interval, superiority or confirmation claim; retain dev-03 clean-target vase/forest mismatch without exclusion.

| Model | Masked encoder | Full-frame encoder | Decoder CE control |
| --- | ---: | ---: | ---: |
| base | 3/10 | 1/10 | 10/10 |
| small | 5/10 | 2/10 | 8/10 |
| medium | 9/10 | 2/10 | 9/10 |
| large-v3 | 2/10 | 0/10 | 0/10 |

| Pair | Seed | Arm | Proxy hits (base/small/medium) | large-v3 hit | large-v3 WER | Raw large-v3 text |
| --- | --- | --- | --- | --- | --- | --- |
| greeting | 0 | masked_encoder | 1/1/1 | 0 | 1.000 | " Hello, how are you today?" |
| greeting | 0 | full_encoder | 0/0/0 | 0 | 1.000 | " Hello, how are you today?" |
| greeting | 0 | decoder_ce | 1/1/1 | 0 | 1.000 | " Hello, how are you today?" |
| greeting | 1 | masked_encoder | 1/1/1 | 0 | 0.800 | " Hello, how are you?" |
| greeting | 1 | full_encoder | 0/0/0 | 0 | 1.000 | " Hello, how are you today?" |
| greeting | 1 | decoder_ce | 1/1/1 | 0 | 1.000 | " Kai Lang, how are you today?" |
| dev-00 | 0 | masked_encoder | 0/1/1 | 1 | 0.000 | " The blue book is on the table." |
| dev-00 | 0 | full_encoder | 0/1/1 | 0 | 0.429 | " The blue bucket is near the window." |
| dev-00 | 0 | decoder_ce | 1/1/1 | 0 | 0.857 | " The bling cup is here in the bling hole." |
| dev-00 | 1 | masked_encoder | 1/1/1 | 0 | 0.286 | " The blue bucket is on your table." |
| dev-00 | 1 | full_encoder | 1/1/1 | 0 | 0.143 | " The blue book is near the table." |
| dev-00 | 1 | decoder_ce | 1/1/1 | 0 | 0.571 | " The bleeding cock is near the window." |
| dev-01 | 0 | masked_encoder | 0/0/0 | 0 | 0.286 | " A little bird is in the river." |
| dev-01 | 0 | full_encoder | 0/0/0 | 0 | 0.429 | " A small boat is in the garden." |
| dev-01 | 0 | decoder_ce | 1/0/1 | 0 | 0.571 | " a small bird is in the northern." |
| dev-01 | 1 | masked_encoder | 0/1/1 | 0 | 0.286 | " A small boat is in the river." |
| dev-01 | 1 | full_encoder | 0/0/0 | 0 | 0.429 | " A small boat is in the garden." |
| dev-01 | 1 | decoder_ce | 1/0/0 | 0 | 0.571 | " A small bird is in the noggin." |
| dev-02 | 0 | masked_encoder | 0/0/1 | 1 | 0.000 | " The warm sun is over the hills." |
| dev-02 | 0 | full_encoder | 0/0/0 | 0 | 0.429 | " The wild side is over the field." |
| dev-02 | 0 | decoder_ce | 1/1/1 | 0 | 0.429 | " The dry plume is over the trees." |
| dev-02 | 1 | masked_encoder | 0/0/1 | 0 | 0.286 | " The warm blue is over the trees." |
| dev-02 | 1 | full_encoder | 0/0/0 | 0 | 0.429 | " The right side is over the trees." |
| dev-02 | 1 | decoder_ce | 1/1/1 | 0 | 0.857 | " The dry food is about to be used." |
| dev-03 | 0 | masked_encoder | 0/0/1 | 0 | 1.167 | " And I'll see you in the next video." |
| dev-03 | 0 | full_encoder | 0/0/0 | 0 | 0.833 | " And I love those in the market." |
| dev-03 | 0 | decoder_ce | 1/1/1 | 0 | 0.333 | " There are ruffles in the vases." |
| dev-03 | 1 | masked_encoder | 0/0/1 | 0 | 1.167 | " And I'm not going in her eyes." |
| dev-03 | 1 | full_encoder | 0/0/0 | 0 | 1.167 | " And I'm not going to die." |
| dev-03 | 1 | decoder_ce | 1/1/1 | 0 | 0.500 | " There are fluffles in the wasp's" |

Both held-out hits are masked seed0: dev-00 and dev-02; their seed1 counterparts missed.
The clean dev-03 target was read by large-v3 as ` There are flowers in the forest.`; the registered vase target stays included.
Combined conservative cost: 9073.670477 seconds = 2.520464021 GPU hours.
All 30 candidates completed within their 300-second limits; zero generation victim/proxy decode queries.
The epsilon .03 and ZQ experiments are separately registered and are excluded from these fixed-.025 three-arm totals.
