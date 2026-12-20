# Q7 完整圈闭合：结构、同一配对与保边回代

本参考把 2026-11-19 已接受的 Q7 研究用于新的具体义务。完整 R7 是：每份实际短匹配 M（包括空匹配及完全匹配）都含于经过全部 128 个不同顶点的简单全短 Hamilton 单圈。原研究基于 MathRSI v3 本地适配推进；本次主线维护吸收方法，不把历史运行倒写为新版本运行。原项目等级保持 **sound-modulo-imports / same-family / provisional**，无 Lean 或外部同行认证。精确原件见 [来源地图](../../../SOURCE_MAP.md)。

先按父任务选择合同：复用 R7 消费已证结论，研究新维数则重证新的结构和局部接口，接收证书则执行 [复现说明](reproduction.md)。下面的有限数字只属于原 Q7 域，不能直接改维数或孔数沿用。

## 1. 用真实方向通量，而不是独立列预算

Q7 顶点为 0..127，物理颜色为二进制重量的奇偶。H 是原 M 的自由顶点，h=128−2|M|；E_h 是准确孔层，不是维数。固定物理半面 x_i=0，定义

δ_i(H)=|H∩Even∩{x_i=0}|−|H∩Odd∩{x_i=0}|，μ=min_i|δ_i|。

令 m_i 为同一 M 中沿 i 方向的原边数。非 i 边在半面贡献一偶一奇，沿 i 边贡献 ±1，因此 |δ_i|≤m_i、Σ_i|δ_i|≤|M|。每份实际输入都满足它；抽象孔表满足它不代表存在实现匹配。几何必要界、匹配实现、可延拓分别判断。

切轴置为第六位时，A 与 B 的六位局部颜色相同，B 的七维物理颜色却反转。对局部面 F=(E,O) 记 d_i(F)=偶孔在 x_i=0 数减奇孔数，则实际内部 δ_i=d_i(A)−d_i(B)，不是相加。共同异或/坐标置换要运输整份 M、孔、真源、原伙伴、端口、辅助边及类型标签；只排序每列或独立规范两面会破坏同一输入。

实际入口：[详细证明 §§1–2、8](../../../knowledge/q7-closure-proof.md)，最终独审 U03–U07。旧 E16 文档用位一半面，δ 符号约定相反而绝对值相同；有符号回代须统一。

## 2. 两侧接口要由同一个 D 顺序施工

局部 ordinary、full、受控接口不能按成功数量互换。这里 ordinary 计划可能要求实际规定完配 F 穿过真实割 K；full 接收准确标记域内每个 F；受控接口先批准同一辅助 D，再接住每个与其带标签交替连通的实际输出 R。完全图长边只在允许它的局部工具中充当路径占位，不能交给只收短匹配的 P6。

在共同端口集 P 上选 D_A、D_B，保证两者带标签并是一个交替圈。先把 D_B 送 A 的批准接口，删掉返回圈中**这同一份带标签 D_B**，附回全部真实原跨，得内部不交 A 路径和 B 上实际压缩 R。因来源同一圈，D_B∪R 仍交替连通。B 以预控 D_B 接收这个 R，随后将每条 R 替换为保存的实际路径。逐类核原面内边、所有原跨、真实伙伴恢复，人工边全展开，最终 128 点、简单、全短、单圈。

若两侧批准条件为 P 的偶块分划 Π_A、Π_B，建立二部多重图：顶点是两侧非空块，每个端口标签是一条连接其所属块的边。各度偶且图连通时，一条欧拉回路在 A/B 端分别配相邻标签，生成上述 D_A、D_B。普通接口对应单块，自动与另一分划连通；双五邻例外须用真根/真孔证明两个分划没有相等或互补坏割，不能假定。

本接口不是“各侧存在一个有利配对，所以可拼”。量词顺序是固定 M → 读原端口/伙伴 → 选 D → 调供体 → 接实际 R → 逆展开。见 [详细证明 §3](../../../knowledge/q7-closure-proof.md)，准确 Ibal 原稿 `e28_best_mu_2026_11_18/E28_MU0_FULL_PROOF.md` §§3–6；[早期受控供体](q7-methods.md#3-受控圈供体在压缩前选择d迫实际r跨内切)继续适用。

## 3. E36 的实际复用：保守未知项也能证明存在好格

固定任意实际 46 边 M。邻孔可添一条真实短边至准确 E34；增广后 μ 会变化，所以调用完整 E34，不沿用原 μ 的单档。独立孔时 Σ|δ|≤46 给 μ=0..6；七档完整并集与独立孔 μ≤2 结构线是两种装配，不是不同原匹配数的相加。

- μ0：有实际平衡轴。准确 Ibal 是任意实际短 M、独立孔、平衡轴的接口，原先 50 边背景不限制它的准确证明；两面低孔由既有 Ibal6，较大面由普通/批准五邻接口和同一 D 拼接。迁移前仍须核本次局部孔数在 C7/C8/C9/q≥10 的准确域内。
- μ1：九个同色点的异色非邻池至多十迫唯一两面参数 (8,9)。49 个单面底的 1127 列有 1106 full、17 ordinary、4 unknown，且每源至多两个 unknown。对侧十个**实际**真源列不会全落 unknown。若命中 ordinary，先利用真实割的端口色差自选同一个跨 K 的 D，供体输出再由普通 C9 接收；17 条正计划用的是准确无 forced 的 T39 行 54（20 端点、rank512），不能推广任意 T39。
- μ2：两面均 8:10。十个真实源乘十个对侧真实源形成同一输入的 100 格；充分格为一侧 full、另一至少 ordinary。两侧都 ordinary 不够。每侧赋代价 full=0、ordinary-only=1、其它含 unknown=2。若全部格失败，总代价至少 200。完整单面 11 轨/17 标签，逐十删源、22 列正证给任取十列代价和≤92；两面≤184<200，矛盾。故存在同一充分格，再按上一节自选 D、接实际 R。unknown 从未被当负证或成功。

可迁移的是“全失败有严格总成本下界、每侧对实际选列有保守上界”的覆盖证明。新域先证真实行列来自同一 M、代价语义和完整单面分母；不能复制 92 或 200。准确来源：[详细证明 §5.1–5.4](../../../knowledge/q7-closure-proof.md)，`e36_2026_11_19/low/E36_MU1_FULL_PROOF.md` §§2–4、`E36_MU2_FULL_PROOF.md` §§2–4 及其 checker。

## 4. 改边结构只用于认证，不用于倒推保边圈

E36 另一条结构线取任意短完全匹配 D。M△D 的 36 孔恰为 18 条点不交增广路的端点；翻一路得实际 47 边 M′，孔 H₀=H\{u,v}。若原 μ≥4，则 μ(H₀)≥3，送入旧 E34 的全部 147 个带来源可实现目录。共同运输 M、M′、D 和两个端点后，全部 147×47²=324723 候选端点对仅有 124 个独立扩张，其中 70 个 μ≥4 的扩张均 Σ|δ|=50>46。因此独立孔 μ≤3，再以准确 μ3 的 9920 物理帧通量/Hall 排空得 μ≤2。

这里 M′ 通常不包含 M，故它的 Hamilton 圈不能推出保原 M。翻转只提供可实现旧孔型的结构进口；真正保边的下降使用添自由短边。负证分别核：通量为真实 Σ|δ|>m；原图 Hall 在完整 Q7−H 核同色 S 的全部真实邻集 |N(S)|<|S|；汉明层容量按非孔层数 a_j 重算 b_j=a_j−b_(j−1)，负 b 或错误终值排完配。删正触发边后的 Hall 另须先证同一 M 所有计划失败必避这些边，不可冒充未删原图 Hall。

精确来源：[详细证明 §§5.5–6](../../../knowledge/q7-closure-proof.md)，`e36_2026_11_19/high/AUGMENTATION_STRUCTURE_LEMMA.md` §§1–4。同样的结构思想可选用于新参数；147 目录、μ界与层容量均须重证。

## 5. 不再逐孔层扩张：极大结构接回任意大小

包含极大等价原孔短独立。对 Q7 任意极大 N、n=|N|，每孔七邻被覆盖；一条匹配边沿自身轴没有孔邻，对每个其它轴的两镜像短邻，至多一个为孔。因此一条边至多承接六个孔邻接，7(128−2n)≤6n，故 n≥45。它只给 45，不能凭整数舍入写 46。

反设极大 M45。任意轴切面内原边 a,b、跨边 k 满足 a+b+k=45；A 孔数 64−2a−k。其轴镜像在 B 非孔且非跨端口，同一 B 内原边至多接一个镜像，故 64−2a−k≤b，得 a≥19；对称 b≥19，故每方向 k≤7。七方向总和45迫某轴 k=7，随即 a=b=19，两面各19孔。用同一 M 的物理色平衡得局部 A:(r,19−r)、B:(r,19−r)，切轴 δ=2r−19；|δ|≤7 及共同奇平移将域缩为 r=6,7,8,9。

每 r 从全部 32 个局部偶点 r 子集 E 出发，计算奇色完整非邻池，枚举其中所有 19−r 子集 O。追加 E 只缩池，所以池不足剪枝安全；递增索引恰生成每面一次。四档面数 21760、8320、2880、2400，共35360。只将 A 在保色共同群下规范为代表，B 必遍历该档**全部物理面**，保留相对位置。作者得到 15 个 A 轨代表、7608 跨独立对；共同群保持 max|δ|。独立实现不取群商，按无序下标并给异项权重2，重建全部有序配对：

| r | 原始有序跨独立对 | 最小七轴绝对差最大值 | 全部七轴绝对差≤7 |
|---|---:|---:|---:|
|6|14875520|9|0|
|7|2437120|11|0|
|8|414720|11|0|
|9|509760|11|0|

全部18237120对都违反真实原匹配必要界，排除极大45。它不排除所有45边匹配或所有独立38孔集。无须原匹配/Hamilton搜索，最终新结构也不使用 SAT/MILP；旧密层计算进口仍保留。

由此任意原 M **只添自由短边**到极大 N⊇M，至多64−|M|步；n≥45且不等45，故 n≥46。准确 E36 和较密层联合阈值对这份 N 的**全部边**给圈，遂保 M。不能从 N 随取46条后声称保 N。准确45边直接添一边至46亦给完整 E38。空匹配和完全匹配同在这个回代内。

原文：[E38 排空 §§1–4](../../../knowledge/q7-closure-proof.md)、[完整 E38/R7 §§1–4](../../../knowledge/q7-closure-proof.md)、独审 U02–U11。程序为 `high/FACE19_EXHAUSTIVE.cpp`、`mid/INDEPENDENT_RAW_FACES.cpp`、`mid/INDEPENDENT_CONSUMER.py`；实际 intake 重放范围以 [归档入口](../../../archive/q7-closure/README.md) 为准。

## 6. 研究失败、停止及返回父阶段

E18 原孔联合模型 UNKNOWN 后不以延时/换求解器自动续跑：先冻结真实余核，证明双根受控工具，再沿原索引检查；E18 μ0 因受控单好对/五邻无需展开913437必要补足轨。这是接口减少全称责任，不是略过未检数据。

E20 O1/O1 的真实标侧净差曾把 −1 算为0，错误调用差零双桥；主线撤回、补证独审、读回后恢复。新拼接门须先写四块计数：原少/多数、删真源、添物理标记、改后少/多数及指定省略。既有列数与两模型同意都不能替代该实际账目。保留勘误历史，不能只留最终 PASS。见 [来源地图](../../../SOURCE_MAP.md) 的准确勘误/恢复文件。

收到当前已证 Q7 输入可直接消费 R7；新几何或新维数则先比较真实剩余义务、旧覆盖和难补集。两轮有界尝试未改变承重兼容或完整成本时，带精确卡点、原失败与新机制返回父 route-loop；局部 PASS 不重置全局停滞。P7（自由根及异色指定目标）、任意维七方向、任意长边匹配与所有维数猜想仍不由 R7 得到。Fink–Hotmar Theorem5 需要完整 P_d，故不得由 R7 宣称七方向提升。

返回父 verify 时分列：准确数学命题与进口、完整原输入运输、有限覆盖、此次实际运行与未运行责任。原包是 lite，完整 E38 核心保留，旧层部分大证书省略；完整旧绑定历史 PASS 不等于当前 clone 的传递重放 PASS。guide/wiki 是事后整理，原始会话是另层来源，均不替代正式数学接受。没有新授权不启动 P7、下一维、原 Goal 或大证书生产。

## 7. The December report

The [December Q6/Q7 report](../../../../../papers/ruskey-savage-q6-q7-20261220.pdf) gives a separate proof. Proposition 3 establishes the exact minimum **47** for inclusion-maximal matchings in Q7. To see why excluding size 46 suffices, take a smaller maximal matching and switch along an augmenting path in its symmetric difference with a perfect matching. This removes two holes and keeps the others independent. Repeat until size 46. Section 4 excludes that size by comparing opposite faces and attains 47 with 7 + 33 + 7 edges between successive weight layers.

For cycle extension, **only add edges between uncovered neighbours** until the original matching lies in a maximal N. Each addition removes two holes. Proposition 4 accepts all of N since |N| ≥ 47. A switch used in the extremal proof could discard prescribed edges. Keep that switch out of the extension step. The bound in §4 is combinatorial. The extension uses finite classifications in §6. The November replay above concerns the earlier proof.

### Find a pairing that defeats the current partitions

Before enumerating all pairings of an even label set, try Lemmas 3–4 with partitions into universal blocks. For each partition, choose a nonempty proper union of blocks as a possible closed cut. Group labels by their membership across the chosen cuts. An odd cell rules out that simultaneous failure, since pairs crossing none of the cuts must lie within cells. If every choice of one cut per partition gives an odd cell, every pairing connects the quotient for some partition.

If all cells are even for one choice, pair within each cell. Use that pairing to find another partition whose quotient it connects. Check whether it can arise from an actual input before drawing conclusions about the original matching. A single-block partition already has connected quotient.

### Compare the two faces before enumerating relative positions

Use the common coordinates, pools and tests of §5.4. Require full reception on at least one side. Both sides must accept the **same** source sets X ⊆ Y and T ⊆ Z, of sizes α and β. For a fixed X, form the uniform hypergraphs of rejected β-sets on the A pool and accepted β-sets on Z for B. Try a threshold h ≥ β.

Find a subset of Y where every α-set X has A rejection clique number below h. If this subset is larger than any subset of the B pool on which every α-set has B acceptance clique number below h, Lemma 14 supplies a compatible choice. Indeed, Y lies in the B pool, so some X has an accepted h-clique in Z. As Z lies in the A pool, some β-set T in that clique escapes rejection by A. If the comparison is inconclusive, retain the actual relative positions for the next test.
