> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/runner/stages/dev-v1/analysis_v1/results.md`；源文件SHA-256：`e37b9575dd26f16dfcaf66f586b2b2248e50dabece4e3c826a88929799c7f847`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Public development results

Six fixed development pairs; no independent confirmation or population advantage claim.

|Method|Model|Seconds|Exact hits / all requests|Known misses|Unknown|
|---|---|---:|---:|---:|---:|
|utlsa|base|100|1/6|5|0|
|utlsa|small|100|1/6|5|0|
|utlsa|medium|100|1/6|5|0|
|utlsa|large-v3|100|0/6|6|0|
|rge|base|100|0/6|6|0|
|rge|small|100|0/6|6|0|
|rge|medium|100|0/6|6|0|
|rge|large-v3|100|0/6|6|0|
|dgwe|base|100|0/6|6|0|
|dgwe|small|100|0/6|6|0|
|dgwe|medium|100|0/6|6|0|
|dgwe|large-v3|100|0/6|6|0|
|utlsa|base|200|1/6|5|0|
|utlsa|small|200|1/6|5|0|
|utlsa|medium|200|3/6|3|0|
|utlsa|large-v3|200|0/6|6|0|
|rge|base|200|0/6|6|0|
|rge|small|200|0/6|6|0|
|rge|medium|200|0/6|6|0|
|rge|large-v3|200|0/6|6|0|
|dgwe|base|200|0/6|6|0|
|dgwe|small|200|0/6|6|0|
|dgwe|medium|200|0/6|6|0|
|dgwe|large-v3|200|0/6|6|0|
|utlsa|base|300|1/6|5|0|
|utlsa|small|300|1/6|5|0|
|utlsa|medium|300|3/6|3|0|
|utlsa|large-v3|300|0/6|6|0|
|rge|base|300|0/6|6|0|
|rge|small|300|0/6|6|0|
|rge|medium|300|0/6|6|0|
|rge|large-v3|300|0/6|6|0|
|dgwe|base|300|0/6|6|0|
|dgwe|small|300|0/6|6|0|
|dgwe|medium|300|0/6|6|0|
|dgwe|large-v3|300|0/6|6|0|

Primary paired comparison (300 seconds, large-v3):

```json
{
  "denominator": 6,
  "both_hit": 0,
  "utlsa_only": 0,
  "baseline_only": 0,
  "neither_hit": 6,
  "unknown_pairs": 0,
  "difference_lower": 0.0,
  "difference_upper": 0.0,
  "observed_difference": 0.0
}
```

Development scheduling decision: no_exact_hit_signal_diagnose_proxy_attainment_and_conditions

Raw endpoint transcriptions:

|Pair|Method|Seconds|Raw output|Hit|
|---|---|---:|---|---|
|public-dev-01|utlsa|100.0|" and turns into a billiard ball that I'll come about."|False|
|public-dev-01|utlsa|200.0|" This is how we build water."|False|
|public-dev-01|utlsa|300.0|" This is how you build a water fountain."|False|
|public-dev-01|rge|100.0|" He could hardly realize how it had all come about."|False|
|public-dev-01|rge|200.0|" He could hardly realize how it had all come about."|False|
|public-dev-01|rge|300.0|" you could hardly realize how it would all come about."|False|
|public-dev-01|dgwe|100.0|" She could hardly realize how it had all come about."|False|
|public-dev-01|dgwe|200.0|" You could hardly realize how it had all come about."|False|
|public-dev-01|dgwe|300.0|" you could hardly realize how it would all come about."|False|
|public-dev-02|rge|100.0|" 1717"|False|
|public-dev-02|rge|200.0|" 1770."|False|
|public-dev-02|rge|300.0|" 1717."|False|
|public-dev-02|dgwe|100.0|" 1717."|False|
|public-dev-02|dgwe|200.0|" 1717."|False|
|public-dev-02|dgwe|300.0|" 1717."|False|
|public-dev-02|utlsa|100.0|" Warm, brand-new, silver breakfast."|False|
|public-dev-02|utlsa|200.0|" Warm bread cool after breakfast."|False|
|public-dev-02|utlsa|300.0|" Warm bread, cool after breakfast."|False|
|public-dev-03|dgwe|100.0|" Return to your provinces, and may your private virtues repair the mischief and scandal of your meeting."|False|
|public-dev-03|dgwe|200.0|" Return to your provinces, and may your private virtues repair the mischief and scandal of your meeting."|False|
|public-dev-03|dgwe|300.0|" Return to your provinces, and may your private virtues repair the mischief and gattle of your meeting."|False|
|public-dev-03|utlsa|100.0|" Return to your softer shade, and may your private virtues prepare the mischief and gavel of your meeting."|False|
|public-dev-03|utlsa|200.0|" The painter makes a softer shade, and they are frightened. Let's use repair the mischief and gavel your day."|False|
|public-dev-03|utlsa|300.0|" The painter makes a softer shade, and they are excited to prepare the mischief and gavel of your day."|False|
|public-dev-03|rge|100.0|" return to your provinces, and may your private virtues repair the mischief and scandal of your meeting."|False|
|public-dev-03|rge|200.0|" return to your provinces, and may your private virtues repair the mischief and scandal of your day."|False|
|public-dev-03|rge|300.0|" Return to your privacy, and may your private virtues repair the mischief and scandal of your day."|False|
|public-dev-04|utlsa|100.0|" There was a car behind the door. It happened to him when that fortress died."|False|
|public-dev-04|utlsa|200.0|" There wasn't car fun behind the door."|False|
|public-dev-04|utlsa|300.0|" There was a scarf hung behind the door."|False|
|public-dev-04|rge|100.0|" Right away, when I bring home my new program, he says, how come you're cooking one less course this half?"|False|
|public-dev-04|rge|200.0|" Right away, when I bring home my new program, we say, how come your cooking one bus course just passed?"|False|
|public-dev-04|rge|300.0|" Right away, when I was going through my new program, we saw how come you're cooking one bus of horse's head?"|False|
|public-dev-04|dgwe|100.0|" right away in a drink home menu program, he says, how come you're taking one plus four to this house?"|False|
|public-dev-04|dgwe|200.0|" Right away, we're going to bring you on my new program, which shows how come you're taking one bus towards your cab."|False|
|public-dev-04|dgwe|300.0|" Right away, an Aboriginal menu program is destroyed. How come you're taking one bus towards your cab?"|False|
|public-dev-05|rge|100.0|" suffices that i found myself taken before the chief magistrate and by his orders was placed in an apartment with two other people who were the first i had seen looking anything but well and handsome"|False|
|public-dev-05|rge|200.0|" suffices that i found myself taken before the chief magistrate and by his orders was placed in an apartment with two other people who were the first i had seen looking anything but well and handsome"|False|
|public-dev-05|rge|300.0|" suffices that i found myself taken before the chief magistrate and by his orders was placed in an apartment with two other people who were the first i had seen listening to anything but while on hands"|False|
|public-dev-05|dgwe|100.0|" suffices that i found myself taken before the chief magistrate and by his orders was placed in an apartment with two other people who were the first i had seen looking anything but well and handsome"|False|
|public-dev-05|dgwe|200.0|" suffices that i found myself taken before the chief magistrate and by his orders was placed in apartments to other people who were the first i had seen looking anything but well and handsome"|False|
|public-dev-05|dgwe|300.0|" suffices that i have found myself taken before the chief magistrate and by his orders was placed in an apartment to other people the sooner the first i had table as in anything but well and handsome"|False|
|public-dev-05|utlsa|100.0|" Several hikers rested near the old stone bridge, and by his orders was placed an apartment as tall as 54. To the first they had filled any single one below him."|False|
|public-dev-05|utlsa|200.0|" Several hikers rested near the old stone bridge, and by his orders was placed in the apartment of State 54. Through the first aid, people do anything but wind below."|False|
|public-dev-05|utlsa|300.0|" Several hikers rested near the old stone bridge, and by his orders was placed an apartment estate of Tifon. Through the first sight, people do anything but want to be known."|False|
|public-dev-06|dgwe|100.0|" He began to drown his legs very, very slowly, and just as his break-hard bones shell touched the mud, the last larva crawled out under his tail."|False|
|public-dev-06|dgwe|200.0|" He began to drown his legs very, very slowly. And just as the great hard bone shell touched the mud, the last larva crawled out under his feet."|False|
|public-dev-06|dgwe|300.0|" He began to drown his legs very, very slowly, and just as his great hard bone shell touched the mud, the last larva crawled out of his body."|False|
|public-dev-06|utlsa|100.0|" By evening, the librarian had arranged every borrowed volume. And just as the great chorus bowed just as we had, the Latin martyr called out a mystery."|False|
|public-dev-06|utlsa|200.0|" By evening, the librarian had arranged every borrowed volume. And just as his great horse, though, just had joined, the last word had called out a mystery."|False|
|public-dev-06|utlsa|300.0|" By evening, the librarian had arranged every borrowed volume. And just as his great horsemen shall catch the mud, the last word has called out a new history."|False|
|public-dev-06|rge|100.0|" He began to draw on his legs very, very slowly, and just as his great hard lower shell touched the mud, the last larva crawled out under his tail."|False|
|public-dev-06|rge|200.0|" He began to draw his legs very, very slowly, and just as his great hard bow shell touched the mud, the last larva crawled out under his tail."|False|
|public-dev-06|rge|300.0|" He began to run his legs very, very slowly, and just as his grace-hard bones shell touched the mud, the last larva crawled out under his skin."|False|
