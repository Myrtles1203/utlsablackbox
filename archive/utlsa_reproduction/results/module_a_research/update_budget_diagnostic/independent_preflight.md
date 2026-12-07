> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/update_budget_diagnostic/independent_preflight.md`；源文件SHA-256：`7257f47841c6ea36dd4e938125f4d7e3a90d181990768312b8af327c50639878`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A15独立预检

独立只读reviewer `/root/a9_review`，root记录。首版最终seal b4044752caecbd34a9868830d429a56f08d3843f71aa9a3860f745cfefd06898。14项实际CPU检查通过，CUDA未初始化。A10更新AST e04253893160688a8daf2d7feb89e418ff7a9c300c42cafaaf1077d49eda7a29逐句一致；11本地、9外部引用，43小模型文件SHA及4大权重缓存元数据通过，初值/source/target与A10逐位相同。

已修复并验证：setup失败捕获、部分端点写入不计完整、300秒实际提交时刻、截断输出不计主命中、失败generate计入查询、全部16端点和72评分槽保留、强制终止后的日志末行恢复。最后的reader修订只改experiment/test/cputests三个文件，旧封存留存；中间损坏拒绝恢复且仍写外层费用。数学方法未改。资源上限使用外层timeout及最终实际时间，不能声称PythonSIGALRM阻止所有GPU阻塞。

科学限制：一组已见输入、同初值重复不构成独立样本；ABBA仅平衡简单线性顺序漂移。固定更新端点不是同成本比较，300秒端点计入诊断保存开销。1600缺失不能与另一方法完成结果作匹配更新优势比较。所有端点封存后统一解码，无受测反馈选取。

首版启动时GPU2被外部使用，停止于CUDA初始化前，4.81秒保守费用留存。此不是科学阴性结果。root已授权v2在新输出前整组迁至空闲GPU3；相同方法/初值/端点/ABBA，剩余上限3595.19秒（旧新合计3600），新seal1848919f327017db88f4f68d387e989d154795ff7b96ff063799a8a7e0c93168。设备与唯一jobID的五行diff由root核实；独立review已通过v2最小diff，所有其他函数AST与test_cpu/cpu_tests保持不变，继承14项检查，无新阻碍。root随后放行，实际PID212745/GPU3已通过两臂两步smoke并进入正式轨迹。
