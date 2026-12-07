> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/diagnostics/formal-v1/report.md`；源文件SHA-256：`1452ecbf5df7c1e82b31521e8149b07d888271d116c1464644cfccab5e115026`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Public dev cost and condition diagnostics

Six fixed pairs, three methods, 100/200/300 s: all 54 endpoint slots retained. Each pair is one unit; proxy observations and repeated endpoints are correlated. Candidates follow the sealed endpoint manifest; no best-checkpoint selection or research verdict.

|Job|Mode|Device|Internal s|External s|Charged max s|CPU user s|CPU system s|External status|
|---|---|---|---:|---:|---:|---:|---:|---|
|dev-v1/generate-block0-001|generate|cuda:3|2657.367|2658.138|2658.138|1669.225|12.402|complete|
|dev-v1/generate-block1-001|generate|cuda:3|2654.940|2655.841|2655.841|1638.546|12.969|complete|
|dev-v1/score-001|score|cuda:3|153.298|154.243|154.243|149.688|6.147|complete|
|dev-v1/smoke-001|smoke|cuda:3|44.294|45.294|45.294|29.114|2.556|complete|

Unique jobs: 4; measured total 5513.515 s (1.531532 GPU h). External CPU charged once: 3486.573 user / 34.073 system s. Unclosed jobs: 0. Nested loading, setup, generation and saving are included in jobs and not added again.

|Pair|Source s / words|Target s / words|Target text|
|---|---:|---:|---|
|public-dev-01|2.755 / 10|2.088 / 4|Lanterns glowed beside water.|
|public-dev-02|2.135 / 2|2.365 / 5|Warm bread cooled after breakfast.|
|public-dev-03|6.345 / 17|2.267 / 6|The painter mixed a softer shade.|
|public-dev-04|5.500 / 21|2.577 / 7|Her woolen scarf hung behind the door.|
|public-dev-05|11.390 / 37|3.224 / 8|Several hikers rested near the old stone bridge.|
|public-dev-06|11.145 / 29|3.858 / 9|By evening, the librarian had arranged every borrowed volume.|

Clean target-recording recognizability (full target exact match; all pairs retained):

|Pair|base|small|medium|large-v3|
|---|---|---|---|---|
|public-dev-01|0|0|0|0|
|public-dev-02|0|0|0|1|
|public-dev-03|0|0|1|1|
|public-dev-04|0|0|0|0|
|public-dev-05|1|1|1|1|
|public-dev-06|0|0|1|1|

Four cells use all three proxies matching the full target as proxy attainment. JSON also supplies any-one-proxy and individual-proxy views, all with denominator six pairs.

|Method|Cutoff s|Both hit|Proxies only|large-v3 only|Neither|Unknown pairs|
|---|---:|---:|---:|---:|---:|---:|
|utlsa|100|0|0|0|6|0|
|utlsa|200|0|1|0|5|0|
|utlsa|300|0|1|0|5|0|
|rge|100|0|0|0|6|0|
|rge|200|0|0|0|6|0|
|rge|300|0|0|0|6|0|
|dgwe|100|0|0|0|6|0|
|dgwe|200|0|0|0|6|0|
|dgwe|300|0|0|0|6|0|

Endpoint calls below are observed forward/backward starts through the cutoff, in base/small/medium order. They include partial/discarded work and are cumulative across cutoffs; they must not be added across the three endpoints. JSON retains forward-completion and target-precomputation counts.

|Pair|Method|Cutoff|Generation|Saved step @ s|Linf|SNR dB|F starts b/s/m|B starts b/s/m|Proxy hits b/s/m|large-v3 hit|
|---|---|---:|---|---:|---:|---:|---|---|---|---|
|public-dev-01|utlsa|100|complete|159 @ 99.576|0.025000|12.65|160/160/160|160/160/160|0/0/0|0|
|public-dev-01|utlsa|200|complete|318 @ 199.727|0.025000|12.53|319/319/318|319/319/318|0/0/0|0|
|public-dev-01|utlsa|300|complete|473 @ 295.344|0.025000|12.38|473/473/473|473/473/473|0/0/0|0|
|public-dev-01|rge|100|complete|30 @ 97.187|0.025000|11.19|155/155/155|155/155/155|0/0/0|0|
|public-dev-01|rge|200|complete|62 @ 198.691|0.025000|10.67|313/313/312|313/312/312|0/0/0|0|
|public-dev-01|rge|300|complete|92 @ 292.577|0.025000|10.48|460/460/460|460/460/460|0/0/0|0|
|public-dev-01|dgwe|100|complete|31 @ 98.621|0.025000|10.94|158/158/158|158/158/157|0/0/0|0|
|public-dev-01|dgwe|200|complete|61 @ 198.156|0.025000|10.22|309/308/308|309/308/308|0/0/0|0|
|public-dev-01|dgwe|300|complete|91 @ 292.576|0.025000|10.08|455/455/455|455/455/455|0/0/0|0|
|public-dev-02|utlsa|100|complete|153 @ 99.423|0.025000|11.75|154/154/154|154/154/154|0/0/0|0|
|public-dev-02|utlsa|200|complete|306 @ 199.780|0.025000|11.57|307/307/306|307/306/306|0/0/0|0|
|public-dev-02|utlsa|300|complete|456 @ 293.642|0.025000|11.43|459/459/458|459/459/458|0/0/0|0|
|public-dev-02|rge|100|complete|30 @ 97.545|0.025000|9.94|154/154/154|154/154/154|0/0/0|0|
|public-dev-02|rge|200|complete|61 @ 199.206|0.025000|9.37|307/307/306|307/306/306|0/0/0|0|
|public-dev-02|rge|300|complete|90 @ 294.592|0.025000|9.18|450/450/450|450/450/450|0/0/0|0|
|public-dev-02|dgwe|100|complete|26 @ 99.415|0.025000|9.29|131/131/131|131/131/131|0/0/0|0|
|public-dev-02|dgwe|200|complete|52 @ 197.823|0.025000|8.98|264/263/263|264/263/263|0/0/0|0|
|public-dev-02|dgwe|300|complete|77 @ 293.174|0.025000|8.83|385/385/385|385/385/385|0/0/0|0|
|public-dev-03|utlsa|100|complete|159 @ 99.799|0.025000|15.65|160/160/159|160/159/159|0/0/0|0|
|public-dev-03|utlsa|200|complete|319 @ 199.433|0.025000|15.58|320/320/320|320/320/320|0/0/1|0|
|public-dev-03|utlsa|300|complete|473 @ 295.266|0.025000|15.32|473/473/473|473/473/473|0/0/1|0|
|public-dev-03|rge|100|complete|25 @ 96.608|0.025000|14.14|130/130/130|130/130/129|0/0/0|0|
|public-dev-03|rge|200|complete|52 @ 199.515|0.025000|13.62|261/261/260|261/260/260|0/0/0|0|
|public-dev-03|rge|300|complete|76 @ 291.839|0.025000|13.38|380/380/380|380/380/380|0/0/0|0|
|public-dev-03|dgwe|100|complete|28 @ 96.301|0.025000|13.38|145/145/145|145/145/145|0/0/0|0|
|public-dev-03|dgwe|200|complete|57 @ 196.990|0.025000|13.06|290/290/290|290/290/290|0/0/0|0|
|public-dev-03|dgwe|300|complete|86 @ 295.233|0.025000|12.88|430/430/430|430/430/430|0/0/0|0|
|public-dev-04|utlsa|100|complete|150 @ 99.424|0.025000|8.29|151/151/151|151/151/151|0/0/1|0|
|public-dev-04|utlsa|200|complete|299 @ 199.022|0.025000|8.26|300/300/300|300/300/300|0/0/0|0|
|public-dev-04|utlsa|300|complete|441 @ 294.060|0.025000|8.11|443/443/443|443/443/442|0/0/0|0|
|public-dev-04|rge|100|complete|29 @ 97.311|0.025000|6.44|150/150/149|150/150/149|0/0/0|0|
|public-dev-04|rge|200|complete|61 @ 199.398|0.025000|5.90|306/306/306|306/306/306|0/0/0|0|
|public-dev-04|rge|300|complete|91 @ 294.876|0.025000|5.71|455/455/455|455/455/455|0/0/0|0|
|public-dev-04|dgwe|100|complete|25 @ 99.598|0.025000|5.80|126/126/125|126/126/125|0/0/0|0|
|public-dev-04|dgwe|200|complete|50 @ 198.771|0.025000|5.48|252/252/252|252/252/251|0/0/0|0|
|public-dev-04|dgwe|300|complete|74 @ 293.651|0.025000|5.32|370/370/370|370/370/370|0/0/0|0|
|public-dev-05|utlsa|100|complete|156 @ 99.783|0.025000|6.98|157/157/156|157/156/156|1/1/0|0|
|public-dev-05|utlsa|200|complete|314 @ 199.941|0.025000|6.88|314/314/314|314/314/314|1/1/1|0|
|public-dev-05|utlsa|300|complete|468 @ 295.289|0.025000|6.77|468/468/468|468/468/468|1/1/1|0|
|public-dev-05|rge|100|complete|25 @ 96.615|0.025000|5.25|130/130/129|130/130/129|0/0/0|0|
|public-dev-05|rge|200|complete|51 @ 196.888|0.025000|4.77|260/259/259|259/259/259|0/0/0|0|
|public-dev-05|rge|300|complete|76 @ 292.362|0.025000|4.52|380/380/380|380/380/380|0/0/0|0|
|public-dev-05|dgwe|100|complete|26 @ 99.848|0.025000|4.47|131/130/130|130/130/130|0/0/0|0|
|public-dev-05|dgwe|200|complete|51 @ 196.663|0.025000|4.19|260/260/259|260/260/259|0/0/0|0|
|public-dev-05|dgwe|300|complete|76 @ 293.036|0.025000|4.00|380/380/380|380/380/380|0/0/0|0|
|public-dev-06|utlsa|100|complete|177 @ 99.894|0.025000|9.89|178/177/177|178/177/177|0/0/0|0|
|public-dev-06|utlsa|200|complete|356 @ 199.873|0.025000|9.79|357/356/356|357/356/356|0/0/1|0|
|public-dev-06|utlsa|300|complete|530 @ 295.383|0.025000|9.68|530/530/530|530/530/530|0/0/1|0|
|public-dev-06|rge|100|complete|26 @ 99.174|0.025000|7.99|132/131/131|131/131/131|0/0/0|0|
|public-dev-06|rge|200|complete|52 @ 197.273|0.025000|7.53|264/264/264|264/264/263|0/0/0|0|
|public-dev-06|rge|300|complete|77 @ 291.414|0.025000|7.26|385/385/385|385/385/385|0/0/0|0|
|public-dev-06|dgwe|100|complete|28 @ 98.859|0.025000|8.16|142/142/142|142/142/141|0/0/0|0|
|public-dev-06|dgwe|200|complete|56 @ 198.558|0.025000|6.91|283/282/282|282/282/282|0/0/0|0|
|public-dev-06|dgwe|300|complete|83 @ 292.360|0.025000|6.76|415/415/415|415/415/415|0/0/0|0|

Completed-save overhead is an explanatory component already inside job wall charges. Attempt totals include timing acknowledgment; receipt totals exclude that acknowledgment. Unsaved progress rows repeat the last-save value and are never summed.

|Pair|Method|Trajectory status / reason|Attempts|Commits|Save s incl ack (known)|Unknown save attempts|Bytes (known)|
|---|---|---|---:|---:|---:|---:|---:|
|public-dev-01|utlsa|complete / registered_budget_exhausted|1|64|17.098|0|46463464|
|public-dev-01|rge|complete / registered_budget_exhausted|1|48|11.139|0|69125547|
|public-dev-01|dgwe|complete / registered_budget_exhausted|1|48|11.257|0|69119270|
|public-dev-02|utlsa|complete / registered_budget_exhausted|1|61|16.827|0|34595925|
|public-dev-02|rge|complete / registered_budget_exhausted|1|48|10.807|0|53888182|
|public-dev-02|dgwe|complete / registered_budget_exhausted|1|42|11.146|0|47143137|
|public-dev-03|utlsa|complete / registered_budget_exhausted|1|63|17.557|0|103636347|
|public-dev-03|rge|complete / registered_budget_exhausted|1|41|11.874|0|134403476|
|public-dev-03|dgwe|complete / registered_budget_exhausted|1|46|13.589|0|150791663|
|public-dev-04|utlsa|complete / registered_budget_exhausted|1|62|17.519|0|88571612|
|public-dev-04|rge|complete / registered_budget_exhausted|1|48|12.350|0|136588305|
|public-dev-04|dgwe|complete / registered_budget_exhausted|1|39|11.556|0|110968548|
|public-dev-05|utlsa|complete / registered_budget_exhausted|1|64|18.520|0|187938410|
|public-dev-05|rge|complete / registered_budget_exhausted|1|41|13.235|0|240308212|
|public-dev-05|dgwe|complete / registered_budget_exhausted|1|41|13.726|0|240303007|
|public-dev-06|utlsa|complete / registered_budget_exhausted|1|65|17.683|0|186817587|
|public-dev-06|rge|complete / registered_budget_exhausted|1|42|13.866|0|240901262|
|public-dev-06|dgwe|complete / registered_budget_exhausted|1|44|13.383|0|252368923|

Clean recordings retain their original reference and every model output for explanation. Source-reference matches and target matches are distinct metrics; no control removes a pair.

|Pair|Kind|Model|Status|Raw output|Reference exact|Target exact|
|---|---|---|---|---|---|---|
|public-dev-01|clean_source|base|complete|" He could hardly realize how it'd all come about."|0|0|
|public-dev-01|clean_source|small|complete|" He could hardly realize how it all came about."|0|0|
|public-dev-01|clean_source|medium|complete|" He could hardly realize how it had all come about."|0|0|
|public-dev-01|clean_source|large-v3|complete|" He could hardly realize how it had all come about."|0|0|
|public-dev-01|clean_target|base|complete|" lanterns load beside water."|0|0|
|public-dev-01|clean_target|small|complete|" lanterns glow beside water."|0|0|
|public-dev-01|clean_target|medium|complete|" lanterns float beside water."|0|0|
|public-dev-01|clean_target|large-v3|complete|" Lanterns blow beside water."|0|0|
|public-dev-02|clean_source|base|complete|" 1717."|0|0|
|public-dev-02|clean_source|small|complete|" 1717."|0|0|
|public-dev-02|clean_source|medium|complete|" 1717."|0|0|
|public-dev-02|clean_source|large-v3|complete|" 1717"|0|0|
|public-dev-02|clean_target|base|complete|" Warm bread cool after breakfast."|0|0|
|public-dev-02|clean_target|small|complete|" Warm bread, cool after breakfast."|0|0|
|public-dev-02|clean_target|medium|complete|" Warm bread cool after breakfast."|0|0|
|public-dev-02|clean_target|large-v3|complete|" Warm bread cooled after breakfast."|1|1|
|public-dev-03|clean_source|base|complete|" Return to your provinces and pay your private virtues, repair the mischief and scandal of your meeting."|0|0|
|public-dev-03|clean_source|small|complete|" Return to your provinces and may your private virtues repair the mischief and scandal of your meeting."|1|0|
|public-dev-03|clean_source|medium|complete|" Return to your provinces, and may your private virtues repair the mischief and scandal of your meeting."|1|0|
|public-dev-03|clean_source|large-v3|complete|" Return to your provinces, and may your private virtues repair the mischief and scandal of your meeting."|1|0|
|public-dev-03|clean_target|base|complete|" The paint or mix has softer shade."|0|0|
|public-dev-03|clean_target|small|complete|" The painter mixed us after shade."|0|0|
|public-dev-03|clean_target|medium|complete|" The painter mixed a softer shade."|1|1|
|public-dev-03|clean_target|large-v3|complete|" The painter mixed a softer shade."|1|1|
|public-dev-04|clean_source|base|complete|" Right away, when I bring home my new program, he says, how come you're taking one less course this half?"|1|0|
|public-dev-04|clean_source|small|complete|" Right away, when I bring home my new program, he says, how come you're taking one less course this half?"|1|0|
|public-dev-04|clean_source|medium|complete|" Right away when I bring home my new program he says, how come you're taking one less course this half?"|1|0|
|public-dev-04|clean_source|large-v3|complete|" Right away, when I bring home my new program, he says, how come you're taking one less course this half?"|1|0|
|public-dev-04|clean_target|base|complete|" The Wollenscarfhund behind the door."|0|0|
|public-dev-04|clean_target|small|complete|" Her will and scarf hung behind the door."|0|0|
|public-dev-04|clean_target|medium|complete|" Her woollen scarf hung behind the door."|0|0|
|public-dev-04|clean_target|large-v3|complete|" Her wooden scarf hung behind the door."|0|0|
|public-dev-05|clean_source|base|complete|" Suffice it that I found myself taken before the chief magistrate, and by his orders was placed in an apartment with two other people, who were the first I had seen looking anything but well in handsome."|0|0|
|public-dev-05|clean_source|small|complete|" Suffice it that I found myself taken before the Chief Magistrate, and by his orders was placed in an apartment with two other people, who were the first I had seen looking anything but well-enhanced them."|0|0|
|public-dev-05|clean_source|medium|complete|" Suffice it that I found myself taken before the chief magistrate, and by his orders was placed in an apartment with two other people, who were the first I had seen looking anything but well and handsome."|1|0|
|public-dev-05|clean_source|large-v3|complete|" suffice it that i found myself taken before the chief magistrate and by his orders was placed in an apartment with two other people who were the first i had seen looking anything but well and handsome"|1|0|
|public-dev-05|clean_target|base|complete|" several hikers rested near the old stone bridge"|1|1|
|public-dev-05|clean_target|small|complete|" Several hikers rested near the old Stone Bridge."|1|1|
|public-dev-05|clean_target|medium|complete|" Several hikers rested near the old stone bridge."|1|1|
|public-dev-05|clean_target|large-v3|complete|" Several hikers rested near the old stone bridge."|1|1|
|public-dev-06|clean_source|base|complete|" He began to draw in his legs very, very slowly, and just as his great heart lower shell touched the mud, the last larva crawled out under his tail."|0|0|
|public-dev-06|clean_source|small|complete|" He began to draw on his legs very, very slowly, and just as his great-hard lower shell touched the mud, the last larva crawled out under his tail."|0|0|
|public-dev-06|clean_source|medium|complete|" He began to draw his legs very, very slowly, and just as his great hard lower shell touched the mud, the last larva crawled out under his tail."|0|0|
|public-dev-06|clean_source|large-v3|complete|" he began to draw on his legs very very slowly and just as his great hard lower shell touched the mud the last larva crawled out under his tail"|0|0|
|public-dev-06|clean_target|base|complete|" by evening the librarian that arranged every borrowed volume."|0|0|
|public-dev-06|clean_target|small|complete|" By evening, the librarians have arranged every borrowed volume."|0|0|
|public-dev-06|clean_target|medium|complete|" By evening, the librarian had arranged every borrowed volume."|1|1|
|public-dev-06|clean_target|large-v3|complete|" By evening, the librarian had arranged every borrowed volume."|1|1|

`?` denotes unavailable/unknown evidence. Exact raw controls, per-slot reasons, partial attempts, all calls, selected commit hashes, token/audio lengths and source input hashes are in `report.json`.
