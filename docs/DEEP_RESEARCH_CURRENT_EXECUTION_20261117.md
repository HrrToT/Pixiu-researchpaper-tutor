# 当前执行状态与剩余交付

更新于 2026-11-30。完整目标仍为《DEEP_RESEARCH_DESIGN_20261012.md》的 DR0—DR5 及第 19 节验收。整体尚未完成。

## 2026-11-30 最近验证

- **Windows 全文缓存路径。** 比较取证版全量回归保留全部 11,056 项基线，共 11,056 项通过、1 项跨任务缓存失败。对失败目录单独复现，149 字符的目录可写入 PDF，但 263 字符的临时索引文件写入失败，导致第二次需要重新下载。原子写入改用同目录的短随机临时文件名，最终 PDF 与索引命名和校验规则不变。同样长度的真实目录已验证可保存与读回。整答诊断、请求覆盖及缓存相关 77 项定向测试均通过。 [首次全量记录](deep-research-evidence/research-comparison-prediction-objects-full-loopback-20261130.json)

- **H2 QNLI 任务对象补写及整答诊断。** 从 BERT 第14页和 RoBERTa 第8页取证，用定向开发样例补写各自的输入与预测输出，保留表格绑定和已验证的联合原判断。真实事实复审接受两条补写，整答仍缺少 RoBERTa 的显式「表5」标签，以及任务和模型设置差异为何阻碍预训练归因的解释。新增 2 次请求、9,481 Token，累计 17 次、74,420 Token。原审核回包可以读取；服务端检查发现正文缺表号时降低整体状态，却未同步写入原因，导致阶段被记为无效回包。新版离线用同一请求与原始回包回放，保留全部三条已核验事实和三个缺口，状态恢复为已审核且有缺口。未发布，也未计独立验收。 [真实复审与诊断回放](deep-research-evidence/h2-qnli-prediction-review-and-local-gap-replay-20261130.json)

- **H2 QNLI 定向复审与预测对象取证。** BERT 只按表1原样写 92.7，其他两条已验证结论和原取证保持一致。新增一次事实复审和一次整答审核，共 8,256 Token、约 13 秒。BERT 条目通过，整答现在确认两项分数和归因边界，仍要求说明分类和排序的输入及输出；额外自动修订在隔离脚本的调用边界内停止，未发送。新版从原 PDF 优先取得 BERT 第14页的正负样本定义和 RoBERTa 第8页的候选答案排序规则，并保留表1、表5及单模型／集成证据。按首轮计划回放，联合写作输入 21,543 字节，取证回放零调用，33 项定向测试通过。原报告仍为部分完成，无独立验收通过。配对规则上一版全量回归 11,056 项通过，保留全部 11,054 项基线。 [整答复审与原文回放](deep-research-evidence/h2-qnli-literal-review-and-prediction-context-replay-20261130.json) · [上一版全量回归](deep-research-evidence/research-h5-shape-specific-pairing-baseline-20261130.json)

- **H4 MobileOne 真实报告的隔离交付。** 逐字沿用首轮完整报告，经 Java/Python HTTP 存入任务，原稿与可编辑副本各保存一次。模拟 Java 已保存后的确认丢失，在重投前修改可编辑副本，重投后编辑、来源和报告版本保持，任务未新增重复成果。重启 Java、Python 后能读回两份正文，仍可按哈希打开 v1 第 8 页和 v2 第 7 页的引用，跨任务取文件返回 404。零模型调用、零生产写入，PDF 就绪由夹具提供。原首轮正文的百分号与教师模型表述仍按原记录保留，人工内容签收待完成。 [交付回执](deep-research-evidence/h4-mobileone-first-isolated-delivery-20261130.json)

- **H5 变维状态配对。** 新版生成要求只配对兼容的共同张量，按各结构形状初始化专用状态与优化器槽位。各组仍独立持有可变副本。原预激活题和随机深度与标签平滑题离线回放保持原草稿、原请求身份及全部证据；新版生成输入分别为 31,952 和 31,993 字节，最大审核批次 31,972 字节，审核项和引用集合均一致。319 项初版定向回归通过。全量采集发现参数化改变了一项旧测试标识，保留原标识并在同一用例检查两个规则版本后，三项定向用例通过。本轮未调用模型。此前页码版本的全量离线回归为 11,054 项，保留全部 11,047 项基线；该全量记录早于本次配对规则。 [配对规则回放](deep-research-evidence/h5-shape-specific-pairing-prompt-replay-20261130.json) · [页码版本全量回归](deep-research-evidence/research-cited-page-list-full-loopback-20261130.json)

- **H5《预激活 × 随机深度》续接真实科学审核。** 沿用原草稿、固定证据和账本，仅新增 2 次 Terra 审核、13,186 Token、约 28 秒，累计 9 次调用、45,442 Token。四条论文事实、测试错误率符号和效应判据通过。审核在设计阶段发现三个相连的问题：变维块后激活 BN 宽度为 [32,32] 或 [64,64]，预激活分别为 [16,32] 或 [32,64]，原草稿要求逐槽可逆复制及相等参数量，无法执行。四条用户要求尚未审核。离线样例独立预初始化两套 BN，只配对相同形状的共同卷积、投影和分类权重，使用各组活动参数创建优化器，并同步更新因素定义和对应步骤。结构及事实预检通过，三个复审批次仍在容量内；未训练、未复审该夹具、未发布、不计独立验收。 [真实审核与形状修订回放](deep-research-evidence/h5-preactivation-science-and-shape-repair-replay-20261130.json)

- **H5 离散页码核验。** 「第10、12页」按两个独立页码核对各自引用，同一版本的第11页并不因夹在两者之间而算已引用。原草稿数值预检通过，三批科学审核输入分别为 11,225、31,496、31,486 字节；修订稿额外加入的八个百分数仍缺少可用的数值绑定。页码校验相关 75 项通过，未发送科学审核。此前门控与指标符号改动在允许 Windows 本地回环的环境中完成全量离线回归，11,047 项通过，保留全部 11,039 项基线。该全量结果对应页码修复之前的代码。 [页码回放](deep-research-evidence/h5-preactivation-page-list-precheck-replay-20261130.json) · [门控与符号全量回归](deep-research-evidence/research-h5-branch-and-effect-full-loopback-20261130.json)

- **H5《预激活 × 随机深度》独立首轮。** 只执行一次，从空运行使用两篇固定 PDF。5 次 Luna 加 2 次 Terra，32,256 Token，账本墙钟 122 秒，未发起外部检索。四组草稿通过结构检查，事实预检将已引用的「第10、12页」中的 12 当作测量值；局部修订增加八个百分数，但该次审核输入未提供可用的数值绑定，仍未进入科学语义审核。保留首轮未定结果。离线候选在原草稿中验证两页归属后可构造三批科学审核输入，使用未引用的第11页时仍拒绝，修订新增的百分数继续受事实检验。本轮离线定位零模型调用，未计入独立验收。 [独立首轮](deep-research-evidence/h5-preactivation-stochastic-depth-first-20261130.json)

- **H5 新冻结题《预激活 × 随机深度》。** 分别使用两篇已有原始 PDF，但固定题检验的是此前未运行的组合和问题。核对 365 条历史任务和 414 份本地模型运行记录，未发现该组合。给定两篇论文、物理页和内容哈希，按上传所用的材料身份，从应用检索器读取预激活、投影、训练门控和推理缩放五个页位，六条原文定位均进入排序片段。冻结要求覆盖四组、普通块与变维块的捷径、归一化更新、预算配对及错误率符号。预检零模型调用、零生产写入，独立首轮尚未开始。 [冻结题](DEEP_RESEARCH_PREACTIVATION_STOCHASTIC_DEPTH_HOLDOUT_20261130.json) · [取证预检](deep-research-evidence/h5-preactivation-stochastic-depth-preflight-20261130.json)

- **H5 门控与效应符号。** 新运行在方案生成时要求写明关闭分支后仍执行的路径和捷径投影。在审核请求中写明较高更优的指标取负，较低更优的指标直接作为损失，以固定四组顺序计算对比。用保存的随机深度与标签平滑案例离线回放，旧生成及审核身份匹配，新版生成请求为 31,992 字节，三批审核请求为 9,200、31,972、29,999 字节，各批取证与检查编号均保持一致。原草稿按原响应重新编译后保持一致。相关套件 316 项通过，最终文字的两项定向检查再次通过。完整离线回归已启动；本轮未调用模型，原科学审核结果继续保留。 [取证与请求回放](deep-research-evidence/h5-branch-effect-prompt-replay-20261130.json)

- **H5 实际截止规则修订及复审。** 沿用已审核的草稿，真实修订更新共享截止规则、最终测试清单准备及四组复制门槛，并清空原待定列表；输入准备及失败时停止的规则逐字保留。复用事实审核，修订和两批复审共新增 3 次 Terra 调用、26,889 Token，约 49 秒，累计 12 次调用、70,390 Token。原复审在最后一批把四组名称误当成数组下标。新版仅在组名与已有 ID 精确一致且该写法不是合法位置下标时解析为组名。用不变的三批响应离线回放，15 项均得到有效判定，12 项通过，196 项定向回归通过。共享计时和四项用户要求均通过；变维块在残差分支关闭时的投影捷径仍未明确，另有一项效应符号审核将仅转换较高更优指标的规则误读为必须翻转错误率。科学审核仍未通过，未执行最终正文审核，未发布，也不计入独立验收。 [真实修订与离线回放](deep-research-evidence/h5-factorial-deadline-real-repair-and-group-binding-replay-20261130.json)

- **H5 随机深度与标签平滑续跑。** 沿用首轮取证，按原请求执行生成和一次修订，新增 2 次 Terra 调用、13,689 Token。四组方案通过结构检查。隔离脚本原先使用自造论文 ID，阻断 arXiv 版本号的事实预检。改用与正式上传一致的 PDF 内容哈希后，原方案和引文内容保持一致，预检通过。随后 2 次真实审核新增 12,577 Token，累计 9 次调用、43,501 Token。三条事实通过；科学审核因共享时限内的清单写入及完整提交条件不明确，停在设计审核，四条请求覆盖检查尚未执行。用三处定向替换回放生产修订链路，仅修改截止规则、测试清单准备和四组复制前置条件，其他方案字段及事实原样保留。修订输入 31,878 字节，复审最大批次 28,087 字节，离线回放零模型调用。仍需实际修订和复审，未发布，也不计入独立验收。新版离线全量回归 11,039 项通过，保留前版全部 11,038 项。 [材料身份与取证回放](deep-research-evidence/h5-stochastic-depth-label-smoothing-context-and-material-identity-replay-20261130.json) · [科学审核与修订回放](deep-research-evidence/h5-stochastic-depth-label-smoothing-canonical-science-20261130.json) · [全量回归](deep-research-evidence/research-h5-prospective-evidence-allocation-full-20261130.json)

- **H5 随机深度与标签平滑独立首轮。** 冻结题执行一次，5 次 Luna 调用消耗 17,235 Token，账本墙钟 50 秒。真实规划把两个主效应、差中差和预设判据的背景片段当作必需取证，请求完整装入需 36,602 字节，首轮停在生成前。新版保留这些研究要求，把用于拟议分析的背景片段按组作为可选材料。显式的论文事实、方法原文及需要保留上下文的证据仍为必需。沿同一次真实计划和取证回放，四段关键引文全部保留，已校验的输入为 31,966 字节，未调用模型。首轮结果保留为失败，该题转为开发用例。 [独立首轮与组装回放](deep-research-evidence/h5-stochastic-depth-label-smoothing-first-and-allocation-replay-20261130.json) · [原文与数值修复的全量回归](deep-research-evidence/research-h5-stochastic-depth-method-numeric-full-20261130.json)

- **H5 随机深度方法与原文数值回放。** 新版为点名的随机深度论文保留物理第 4 页的逐批门控、第 5 页的 Bernoulli 定义和第 7 页的推理缩放。若宽片段的周边存在乱码，系统可重新定位无损的连续原文；引文本身有乱码时仍拒绝。沿上轮保存的计划自动取得这三段及随机擦除第 3 页，原有 10 条必需证据全部保留，输入 31,991 字节。数值预检识别维度中的连字符写法和原文显式等式里的小数空格，维度调换、数值更改和没有等式绑定的小数仍会被拒绝。保存的修订稿通过预检，科学审核请求为 31,772 字节。334 项定向测试通过，未发起科学审核或重新生成。 [自动取证与数值回放](deep-research-evidence/h5-stochastic-depth-method-and-numeric-replay-20261130.json) · [引文校验全量回归](deep-research-evidence/research-h5-intervention-quote-context-full-20261130.json)

- **H5 随机擦除与随机深度独立首轮。** 两篇冻结论文只提交一次，7 次模型调用，32,866 Token，账本墙钟 114 秒。原始方案通过四组结构检查，随机擦除第 3 页的依据逐字核对。首次预检拦住了关于摘录缺失公式的断言及图像尺寸；一次修订后，原文里的 `32-by-32` 和 `0 .5` 仍未与草稿数值匹配。随机深度第 7 页的推理缩放公式已读取，未装入生成输入。最终未定，未发送科学审核，保留首轮记录并作为后续故障定位用例。 [独立首轮与原文诊断](deep-research-evidence/h5-random-erasing-stochastic-depth-first-live-20261130.json)

- **H5 完整引文的容量校验。** 随机擦除与 mixup 的开发预检中，两篇第 3 页的关键原文都已选入。为满足输入上限，证据组装省掉了随机擦除引文的周边文字，旧校验仍要求保留周边。新版按同一归属和逐字核验规则确认哪些独立引文可以省掉周边，原文与定位仍逐项核对。沿完整本地路径回放，随机擦除与 mixup 的同权重公式均进入 31,859 字节的已校验请求，零模型调用。202 项定向测试通过。该题用于定位修复，留作开发用例。 [请求回放](deep-research-evidence/h5-random-erasing-mixup-quote-only-input-replay-20261130.json) · [此前自动取证全量回归](deep-research-evidence/research-h5-intervention-evidence-full-20261130.json)

- **H5 自动保留干预原文。** 首轮只读到了随机擦除第 3 页开头，截在算法正文之前。标签平滑第 1 页虽已取到，但未进入写作输入。新版按题目中明确点名的干预与任务内对应论文找原文，并把两段定义保留为必需证据。沿用首轮计划和查询，从本地 PDF 读取后，随机擦除第 3 页与标签平滑第 1 页均逐字核对通过。保留原有 7 条必需证据，增加 2 条方法依据，完整输入 31,684 字节，仍在 32,000 字节内。201 项定向回归通过，本轮未调用模型，未改变首轮验收结论。匹配预算与整数校验上一版的全量回归通过 11,035 项。 [自动取证回放](deep-research-evidence/h5-random-erasing-label-smoothing-automatic-method-evidence-20261130.json) · [预算全量回归](deep-research-evidence/research-h5-matched-arm-budget-integer-full-20261130.json)

- **H5 随机擦除与标签平滑首轮。** 本地从两篇冻结论文定位了各自方法，真实首轮只使用两篇指定论文，6 次模型调用、30,359 Token、账本墙钟 97 秒。草稿给了四条完全相同的训练步数与停止规则，现有编译器要求一条覆盖四组的预算，原运行因此停在结构检查。新版把这类等价声明编译为每组各用一次的同一预算。不同步数、不同停止规则或不完整的组别仍会被拒绝。25 份请求回放保留原证据及旧请求身份，最大 31,954 字节，221 项定向测试通过。原草稿回放通过结构检查，随后仍卡在随机擦除论文表 4 的数值预检。标签平滑第 1 页的目标定义已被实际读取，但没进入写作候选的 20 条证据。首轮结果保留为失败，后续按开发案例处理。 [冻结题](DEEP_RESEARCH_RANDOM_ERASING_LABEL_SMOOTHING_FACTORIAL_HOLDOUT_20261130.json) · [真实执行与离线回放](deep-research-evidence/h5-random-erasing-label-smoothing-first-and-budget-replay-20261130.json)

- **H4 MobileOne 独立首轮。** 同一冻结题执行一次，13 次 OpenAI 请求消耗 71,826 Token，账本墙钟 121 秒。记录为完整报告，正文计 294 字。两版表 8、9 的未蒸馏 top-1 均为 79.4%，手机延迟均为 1.86 毫秒。v2 表 10 的 MEAL-V2 配方下基线和蒸馏后分别为 79.4% 和 81.4%。回答区分了训练设置，三处引用逐字对应两版 PDF 物理第 8、7 页。正文将百分号留作隐含单位，并把「通常由较大模型指导」简化为通用定义。隔离报告未向生产发布，人工签收待完成。 [取证预检](deep-research-evidence/h4-mobileone-baseline-distillation-current-preflight-20261130.json) · [真实执行和原文核对](deep-research-evidence/h4-mobileone-baseline-distillation-first-live-20261130.json)

- **H5 事实预检。** 共享实验的数值检查将 CIFAR-10 和 CIFAR-100 保留为数据集名称，论文系数和实际测量值仍须在对应引文中成立。事实修订可移除正文中重复显示的自身引文代号，论文里的同名符号保留。用 R-Drop 首轮的原始草稿和修订响应回放，两份都通过事实预检，进入科学审核的输入分别为 31,922 和 31,927 字节。原始修订响应及其摘要一致，恢复读取未重派调用。本次零模型请求，首轮独立结果仍为未定。 [事实预检回放](deep-research-evidence/h5-rdrop-fact-precheck-replay-20261130.json) · [克隆输出的完整回归](deep-research-evidence/research-h5-clone-output-full-20261130.json)

- **H5 克隆输出与 R-Drop 独立首轮。** 新版 OpenAI 格式要求克隆步骤声明输入与输出，空克隆在生成格式阶段被拒。应用仍检查共享与组内状态的身份和权限。23 份历史请求保留原证据，最大 31,891 字节。R-Drop 与标签平滑冻结题只提交一次，7 次模型调用、30,249 Token、账本墙钟 106 秒。实际草稿通过结构检查，四组有独立状态副本、测试准备有共享上限。事实预检将比较边界中的 CIFAR-10 当作引文里的数字，拦下包含 GLUE 试验系数的事实；一次自动修订又把内部引文代号写进正文，最终为未定，未发送科学审核。零模型对照只把边界里的数据集改称「本方案所用数据集」，保留原 GLUE 数值和引文，前置检查通过。独立首轮保持未定，本题转入开发定位。 [克隆格式回放](deep-research-evidence/h5-clone-output-native-replay-20261130.json) · [独立首轮与事实诊断](deep-research-evidence/h5-rdrop-label-smoothing-first-live-20261130.json)

- **H5 测试准备预算直接约束生成。** 新版 OpenAI 格式区分测试准备和评估，测试准备必须有共享预算引用。应用仍核对预算存在、为正的共享壁钟上限及连续准备范围。22 份保存请求以原证据重建，最大 31,928 字节，207 项定向测试通过。原 CutMix 与 Dropout 草稿无预算时被新格式拦截，指向训练步数预算时被业务校验拦截，指向既有共享上限后结构通过。真实复测复用取证，仅新增一次 Terra 生成，11,852 Token、约 44 秒，测试准备已绑定共享上限。当前响应未声明克隆产生的组内状态，后续干预和训练试图更新共享初始状态，因此仍未进入审核。零模型夹具分离共享初始状态与组内副本后通过结构检查。原首轮与本次复测均保留失败结果。 [格式回放](deep-research-evidence/h5-preparation-budget-native-replay-20261130.json) · [真实复测和克隆诊断](deep-research-evidence/h5-cutmix-dropout-preparation-budget-generation-recheck-20261130.json)

- **CutMix 与隐层 Dropout 独立首轮。** 冻结题只提交一次，6 次模型调用、30,234 Token、账本墙钟 98 秒。模型返回符合传输格式，测试状态与训练隔离，但测试准备的 `budgetId` 为空，方案结构检查拒绝，未进入科学审核。零模型诊断只把该步骤关联至已有的连续共享准备预算，原预算上限及其他步骤不改动，结构检查通过并可绑定科学审核。原首轮保持失败，本题已用于故障定位并退出独立验收集。 [首轮与预算诊断](deep-research-evidence/h5-cutmix-dropout-first-live-20261130.json)

- **H5 开发案例收尾与新独立题预检。** 用正式验证入口复用已保存的科学审核和正文审核，零模型调用生成同一报告的发布证书，未写入工作区。另冻结 CutMix 与隐层 Dropout 的独立四组题，应用本地读取确认 CutMix 的掩码与 Beta 分布，以及 Dropout 的伯努利掩码和测试处理。较宽的 Dropout 检索词未取齐正文，用训练与测试口径分别查询后通过，尚未生成方案。 [开发题证书回放](deep-research-evidence/h5-weight-decay-conditional-data-final-audit-recheck-20261130.json) · [新冻结题](DEEP_RESEARCH_CUTMIX_DROPOUT_FACTORIAL_HOLDOUT_20261130.json) · [本地取证预检](deep-research-evidence/h5-cutmix-dropout-runtime-preflight-20261130.json)

- **H5 待准备数据的最终审核。** 新规仅改写实验方案中系统生成的辅助审核条件。对尚未提供的数据，正文须说明现有论文能证明的范围、拟用成员与待核验证据、运行前检查及停止条件。用户明确要求的事实核查、已取得资产的证据要求、原研究计划和报告正文均保留。保存的权重衰减与标签平滑案例只新增一次输入计数和一次正文审核，8,939 Token、约 32 秒。原方案和引文完全相同，15 项科学检查复用，最终正文审核无缺口。上一版的部分审核仍独立留档，不能直接用作新版审核。该题为开发复验，未运行实验、未发布，也未计独立验收。 [新版最终审核](deep-research-evidence/h5-weight-decay-conditional-data-final-audit-recheck-20261130.json)

- **H5 单次修订通过科学复审，最终审核保留材料缺口。** 沿用已通过的事实批次，只发出一次修订和两批复审，新增 27,465 Token。修订把显存峰值读取明确放在最后一次更新同步后、保存前，15 项科学检查全部通过。报告模板原先额外写入「完整拟合窗口」，新版改为引用已经核对的测量口径，科学审核和引文绑定不变。第一次组装最终审核时隔离脚本未放行输入计数接口，请求尚未发出。修正后只执行一次输入计数和一次正文审核，新增 8,977 Token。正文一致性通过，唯一缺口是两篇指定论文不能核实拟用 CIFAR-10 官方批次的实际成员；第 11 页的 40k/10k 是平滑论文自己使用的训练和验证划分。保留数据尚待取得的边界，未发布，仍不计独立验收。 [实际修订与复审](deep-research-evidence/h5-weight-decay-memory-window-real-repair-20261130.json) · [最终正文审核](deep-research-evidence/h5-weight-decay-memory-report-final-audit-20261130.json)

- **H5 已通过事实审核，设计审核发现显存计量问题。** 复用权重衰减方案和取证，事实及设计两批各发送一次，共新增 12,409 Token。三条来源事实通过；设计审核发现训练步骤包含保存检查点，但峰值显存的描述排除了保存，两处对计量范围的定义不一致，因此按既定早停规则保留具体缺口，第三批用户要求未发送。隔离脚本在第二批实际发出前误用 24,000 字节默认限制，续接改用正式服务的 32,000 字节设置并保留第一批原响应。零模型修订夹具将峰值读取固定在最后一次更新同步后和保存之前，保留来源事实、组别、数据及预算，修订请求为 31,837 字节。新审核计划可复用已通过的事实审核。修订夹具仍待核验，独立 H5 未通过。 [真实审核与计量回放](deep-research-evidence/h5-weight-decay-attribution-live-review-and-memory-window-replay-20261130.json)

- **H5 论文代号处理。** 对新建共享实验，只有事实正文开头的代号与该条全部引文的论文一致、题名相符且原文没有同名符号时，应用才用论文标题呈现。原始响应和引文不改写，审核前记录改动并在重放时检验。保存的权重衰减草稿自动处理三处代号，原有引文和全部必需证据保留。三批审核均低于 32,000 字节，最后一批重新组装时少带一条可选的特征可视化摘录。离线预检通过，尚未新增科学审核。 [来源代号回放](deep-research-evidence/h5-shared-fact-source-attribution-replay-20261130.json)

- **H5 新格式单次真实复测。** 保留原权重衰减题的取证，新增一次 Terra 方案生成，11,352 Token、约 50 秒。服务返回的新格式通过应用校验，训练步骤没有读取测试准备的输出，方案进入待审核。审核组装过程中，三条来源事实因正文里带有内部论文代号被拦。离线只将代号改为已有论文标题或省略重复代号，四处引文绑定保留，事实预检通过。未发送科学审核，也未将开发复测计为独立验收。当前源码的 515 个模块、11,023 项全量回归通过。 [全量回归](deep-research-evidence/research-h5-typed-split-state-full-20261130.json) · [单次生成与审核预检](deep-research-evidence/h5-weight-decay-typed-state-generation-recheck-20261130.json)

- **H5 在生成格式中隔离测试状态。** 新运行的 OpenAI 方案格式区分普通状态与测试准备产生的状态，测试划分证书、计数和哈希均属于后一类。拟合、克隆及普通准备无法在受约束输出中引用测试状态。测试准备和最终评估保留读取权限，应用仍独立检查每个状态的创建、读取和用途。用权重衰减首轮草稿回放，保留越界引用时两层都拒绝，移除此训练依赖后通过，划分核验保留；将测试证书伪装成训练状态同样被拒绝。17 份 H5 与 D3 保存请求可用原证据和上下文重建，最大输入 31,728 字节，低于 32,000 上限。新版格式尚待真实提供方验证。 [格式与依赖回放](deep-research-evidence/h5-typed-split-state-replay-20261130.json)

- **H5 权重衰减与标签平滑独立首轮**。新题明确要求 2×2 四组，应用在零模型预检中读到 AdamW 物理第 3 页的更新规则和标签平滑物理第 1 页的目标分布。审核分包修复通过 515 个模块、11,023 项全量回归，全部基线用例保留。新题只提交一次，6 次模型请求、27,971 Token、账本墙钟 90 秒。生成响应通过结构化格式检查，训练准备却读取测试划分预检产生的状态，触发依赖隔离检查，未进入科学审核。离线仅从训练准备移除这一依赖，划分核验和其他步骤保留，方案通过结构检查并可绑定到审核。原首轮保持失败，转入开发验证，无独立 H5 通过。 [全量回归](deep-research-evidence/research-h5-fact-packet-scope-full-20261130.json) · [冻结题和预检](deep-research-evidence/h5-weight-decay-label-smoothing-runtime-preflight-20261130.json) · [首轮与诊断](deep-research-evidence/h5-weight-decay-label-smoothing-first-live-20261130.json)

- **H5 RandAugment 与 Random Erasing 析因方案**。冻结题首轮只执行一次，共 7 次调用、35,176 Token、账本墙钟 100 秒。四组、五个配对种子和每次训练步数进入草稿，结构检查通过。首批审核同时看到了完整方案，但其响应只允许引用来源事实，因此两条方案质疑的五处合法字段被响应架构拒绝，首轮未定。新版首批只审核分配的来源事实，入参由 23,930 降至 10,921 字节，设计与用户要求审核请求保持一致。离线用原材料、原草稿和原始审核响应重放，核对了字段范围及后续设计审核的响应架构。218 项定向回归通过。本题已用于修复，退出独立验收集，仍需验证真实的完整审核和科学结论。 [冻结题](DEEP_RESEARCH_RANDAUGMENT_RANDOM_ERASING_FACTORIAL_HOLDOUT_20261130.json) · [首轮与审核分包回放](deep-research-evidence/h5-randaugment-random-erasing-first-and-review-scope-replay-20261130.json)

- **H4 MobileOne-S0 首轮与长表取证**。章节选证修复通过 515 个模块、11,022 项全量离线回归。两版 MobileOne 的 S4 预检发现修订稿基线未取到，没有发送模型。按同样的比较、蒸馏与引用要求另冻结 S0 题，单次执行 7 次模型调用、31,725 Token、账本墙钟 49 秒，结果未定。实际研究中，v2 表 9 证据未进入综合，表 10 的读段缺少完整目标行及配方。草稿给旧稿表 8 的原值 `71.4` 加百分号，数字核验拦截，修订返回空数组。新版在有唯一表注时允许较长原表窗口，仍按原文整行截断并核对版本。用原规划通过正式节点自动保留 v1 第 8 页表 8 以及 v2 第 7 页表 9 和表 10，综合输入 23,932 字节，未触发模型。48 项定向测试通过，原首轮不计独立验收，S0 已转入开发验证。 [章节选证全量回归](deep-research-evidence/research-h4-owned-section-result-full-20261130.json) · [新题预检](deep-research-evidence/h4-mobileone-s0-distillation-runtime-preflight-20261130.json) · [真实首轮与离线修复](deep-research-evidence/h4-mobileone-s0-first-and-long-table-replay-20261130.json)

- **H4 自动选证回放**。当问题点名某版论文的章节并要求核对另报的结果时，应用按已验证版本及 PDF 正文标题确定章节范围，保留可逐字定位的额外测量。用 EdgeNeXt 首轮规划走本地正式读取、原文提取、物理页定位和综合入参，自动保留两版表 2 和 v3 第 10 页刚才漏掉的 81.1% 蒸馏段落。针对 v3 的章节要求未为 v1 加入该段。输入为 23,960 字节，低于原有 24,000 字节上限，47 项定向用例通过。回放未发送模型，首轮判定仍为部分完成。 [正式节点选证回放](deep-research-evidence/h4-edgenext-native-section-result-selection-20261130.json)

- **H4 EdgeNeXt 独立首轮**。表头拼接修复通过 515 个模块、11,020 项全量离线回归，保留全部 11,016 项基线。冻结题单次执行 9 次模型调用、40,336 Token、账本墙钟 66 秒，终态为部分完成。两版表 2 的 256×256 结果均为 79.4%，四处已发布引用都可定位到原 PDF。报告将 v3 第 4.3 节的 78.8% 错当作另报结果，漏掉同节后段的 81.1% 和知识蒸馏设置。该段已被读取和定位，但没有进入综合。离线容量探针将原有两条表 2 引文和这条正确段落一并供给原综合入口，组装输入 23,943 字节，仍低于 24,000 字节。此次人工固定证据仅验证容量，未验证自动选证或生成完整答案。原首轮不计独立验收通过。 [全量回归](deep-research-evidence/research-h4-fused-revision-table-headers-full-20261130.json) · [首轮和容量探针](deep-research-evidence/h4-edgenext-distilled-classification-first-and-selection-probe-20261130.json)

- **H4 新候选筛查**。多表版本取证修复通过 515 个模块、11,016 项全量回归。FastViT v2 的 PDF 解析文本有两处表头拼接，应用曾漏取表 7 的行与指标定义。修复后两版表 6 和 v2 表 7 都已按物理第 7 页取证，45 项定向回归通过。FastViT 因用于修复转为开发案例，无模型调用。EdgeNeXt 冻结为独立替补，应用离线核对了两版表 2 的 256×256 同条件值及 v3 另报的知识蒸馏值，尚未生成回答。 [多表全量回归](deep-research-evidence/research-h4-revision-table-windows-full-20261130.json) · [FastViT 修复前后](deep-research-evidence/h4-fastvit-fused-table-headers-replay-20261130.json) · [EdgeNeXt 冻结题](DEEP_RESEARCH_EDGENEXT_DISTILLED_CLASSIFICATION_HOLDOUT_20261130.json) · [取证预检](deep-research-evidence/h4-edgenext-distilled-classification-runtime-preflight-20261130.json)

- **H4 多表取证回放**。版本简称绑定修复通过 515 个模块、11,015 项全量离线回归，保留全部 11,006 个基线用例。再查 MobileViT 首轮发现，v2 表 3 目标行在读取窗口后方被截断，v2 表 11 的批大小及实现脚注进入了证据池但未随数值进入综合。新版在已验证的论文版本中优先保留用户明确点名的原表、表注及同页连续说明。用原规划回放本地读取、字面提取、物理页定位和综合入参，保留两版第 9 页表 3 及 v2 第 19 页表 11，入参 23,886 字节。回放停在模型调用前，科学内容与独立 H4 仍待验收。 [简称绑定全量回归](deep-research-evidence/research-h4-shorthand-revisions-preserved-full-20261130.json) · [正式取证入口回放](deep-research-evidence/h4-mobilevit-multiple-table-window-replay-20261130.json)

- **H5 划分隔离定向复测**。整合两项修复的 11,006 项离线回归通过，随后复用首轮的五次常规请求，只新增一次 Terra 生成（12,136 Token，约 52 秒）。新草稿先取得材料并分开训练与测试态，但初始化仍引用测试态，且评估准备占用独立计时，切断共享准备预算，故结构检查失败。离线删除该初始化依赖、将评估准备纳入同一连续截止时间后，保留原因素与训练步骤，通过硬检查。故意恢复测试态引用仍被拒绝。更新的生成指令明确两条边界，重建输入为 31,814 字节，未再次调用模型。 [全量回归](deep-research-evidence/research-imagenet-score-h5-split-full-loopback-20261130.json) · [单次复测与回放](deep-research-evidence/h5-stochastic-depth-dropblock-split-recheck-20261130.json)

- **H4 MobileViT 两版测量条件**。首轮只提交一次，13 次模型请求、52,811 Token，账本墙钟 116 秒，无外部文献搜索。部分报告核实 v1 表 3 的 7.28 ms，未完成 v2 的表 3 和表 11 数值、测量条件及矛盾判断。原文核对确认两版表 3 时间一致，v2 表 11 的设备时间差异来自不同的测试条件。离线用原规划复现仅要求 v2 的表 11 子问题被分给两版的错误。更新后，用户写出的版本简称与查询的完整版本一致时绑定修订稿，另外两个联合子问题仍使用两版。规划回放无模型调用，修复后的最终答案仍待验证；本题已用于诊断修复，退出独立验收集。 [冻结题](DEEP_RESEARCH_MOBILEVIT_DEVICE_LATENCY_HOLDOUT_20261130.json) · [首轮与绑定回放](deep-research-evidence/h4-mobilevit-device-latency-first-and-binding-replay-20261130.json)

- **H5 随机深度与 DropBlock 独立首轮**。只提交一次，6 次模型请求、29,251 Token、账本墙钟 102 秒。草稿将尚未取得的压缩包直接交给评估准备，同一步还创建训练和测试两个固定态，导致初始化与训练读取被标为评估专用的状态，运行在结构检查停止。离线将压缩包获取、训练态准备、测试态准备拆开，原因素、预算和后续步骤保留，新夹具通过硬检查，故意让训练读测试态仍被拒绝。新版生成指令明确三步的依赖关系，原始证据和传输模式保持一致，输入 31,786 字节，低于 32,000 上限。未重发，首轮仍失败，无独立验收通过。 [冻结题](DEEP_RESEARCH_STOCHASTIC_DEPTH_DROPBLOCK_HOLDOUT_20261130.json) · [首轮与划分回放](deep-research-evidence/h5-stochastic-depth-dropblock-first-and-split-replay-20261130.json)

- **H2 原表准确率与输入分辨率**。综合阶段对已绑定的单篇 ImageNet-1K 准确率使用原表分数写法，保留模型原始响应。尺寸核验区分 Input size 224×224 与存储大小。用冻结材料与草稿夹具走正常综合入口，保留 79.8 和 224×224 两项绑定，硬检查通过，外论文单元格和无支持的存储单位仍拒绝。没有额外模型调用或语义核验，真实复测仍为部分结果。 [原值与分辨率回放](deep-research-evidence/h2-deit-imagenet-resolution-score-replay-20261130.json)

- **H2 DeiT 与 PVT 取证修复复测**。515 个模块共 11,006 项回归通过，保留全部 11,005 项基线。同题执行一次，15 次请求、65,803 Token、账本墙钟 85 秒。两篇均绑定指定单元，PVT 的 20.2% 错误率通过审核并发布，整体部分完成。DeiT 草稿将 79.8 写为 79.8%，同时绑定输入尺寸。去掉百分号后，显示字段 Input size 224×224 仍触发通用 Size 检查的误判；同时明确字段为输入分辨率的诊断夹具保留两项绑定并通过硬检查。联合推断未通过语义审核。保留首轮未定结果，无独立验收通过。 [全量回归](deep-research-evidence/research-h2-imagenet-validation-tables-full-loopback-20261130.json) · [复测与离线诊断](deep-research-evidence/h2-deit-pvt-imagenet-table-recheck-20261130.json)

- **H2 准确率与错误率草稿回放**。沿用首轮材料与规划，用固定草稿通过正常分阶段综合入口，产出两条单篇结果及一条联合判断，正文计 310 字。故意在 DeiT 段落使用 PVT 表格单元时仅拦下受影响段落，另两条草稿保留。本次未调用模型，未进行语义核验、真实发布或独立验收。 [草稿回放](deep-research-evidence/h2-deit-pvt-imagenet-candidate-synthesis-replay-20261130.json)

- **H2 ImageNet 验证集列取证**。按双层准确率表头和有明示百分号的错误率表头核对 PDF 绘制坐标与原行。用同一固定材料和首轮规划离线回放，单篇及联合输入均保留 DeiT 第 12 页表 5 的 ImageNet-1K 准确率 79.8 与 PVT 第 7 页表 2 的错误率 20.2%；DeiT 的 ReaL、V2 列未混入请求中的常规验证集。联合输入 20,701 字节，两篇各自的输入也在 24,000 字节上限内。交换指标或数值被拒绝，267 项定向回归通过，零模型调用。原首轮保持未定。 [取证与绑定回放](deep-research-evidence/h2-deit-pvt-imagenet-validation-cells-replay-20261130.json)

- **H2 DeiT 与 PVT 独立留出题**。515 个模块共 11,005 项离线检查通过，保留全部 11,004 项基线。随后按固定题目执行一次，首轮未定，无自动重试。10 次模型请求（Luna 5 次、Terra 5 次），35,279 Token，账本墙钟 61 秒。DeiT 第 12 页表 5 的 79.8 与 PVT 第 7 页表 2 的 20.2 均进入原文证据，两个指定表均无结构化单元，单篇草稿留空，最终无可发布论断。直接回放生产 PDF 解析入口也未恢复这两张表。 [全量回归](deep-research-evidence/research-h2-literal-score-repair-full-loopback-20261130.json) · [冻结题](DEEP_RESEARCH_DEIT_PVT_IMAGENET_DIRECTION_HOLDOUT_20261130.json) · [独立首轮](deep-research-evidence/h2-deit-pvt-imagenet-direction-first-20261130.json)

- **H2 原表得分修订**。复用真实复测保存的 BERT 草稿。仅当单篇论断绑定同版原文中可定位的分类表格单元、原表分数无单位、唯一数值问题是草稿附加百分号时，先按原表得分生成本地候选。回放保留 BERT 第 6 页表 1 的 92.7、引用和原表坐标，改成 92.8、替换来源版本或存在额外审核问题仍被拒绝。314 项定向检查通过。回放零模型调用，候选仍须独立语义与整答审核，原真实结果保持部分完成。 [本地修订回放](deep-research-evidence/h2-qnli-literal-score-local-repair-20261130.json)

- **H2 评测设置真实复测**。新版 515 个模块共 11,004 项全量回归通过。用原题只执行一次，13 次请求（Luna 5 次、Terra 8 次），56,683 Token，约 80 秒。两项分数分别绑定表 1 和表 5，三段草稿均生成。发布时保留了 RoBERTa 单篇和涵盖两种设置的联合判断。BERT 单篇草稿为表 1 的 92.7 添加了百分号，数值核验拦下，修订未生成候选。保存的同一草稿以原表得分 92.7 重放，硬检查通过，改成 92.8 仍被拒绝。结果保持部分完成，无新增独立验收通过。 [全量回归](deep-research-evidence/research-h2-owned-benchmark-settings-full-loopback-20261130.json) · [真实复测与数值回放](deep-research-evidence/h2-qnli-owned-boundary-live-recheck-20261130.json)

- **H2 评测设置归属**。对明确要求比较预测形式和单模型或集成的联合目标，沿用两篇论文的归属校验。用 QNLI 首轮材料和可追溯的本地草稿夹具验证，两条单篇结果与一条联合结论均通过编译，正文 246 字。故意把一个设置换成另一篇论文的引用时，联合结论被隔离，两条有效单篇结果仍保留。主工作区定向回归 197 项通过，回放未调用模型。独立首轮仍为部分结果。 [归属校验回放](deep-research-evidence/h2-qnli-owned-boundary-replay-20261130.json)

- **H2 联合取证全量回归**。515 个模块共 11,003 项离线检查通过，保留全部 11,002 项基线。 [全量回归](deep-research-evidence/research-h2-classification-context-full-loopback-20261130.json)

- **H2 QNLI 联合写作取证**。在同一首轮原始材料上回放，保留两张测试表，并补齐四段评测设置的原文。BERT 的分类设置来自第 5 页、单模型来自第 6 页，RoBERTa 的 QNLI 排序与测试集成来自第 8 页。四段均通过归属和原文检查，联合输入为 21,137 字节，仍低于 24,000 字节上限。189 项定向检查通过。没有追加模型调用或修改首轮结果。 [联合写作取证](deep-research-evidence/h2-qnli-comparison-context-replay-20261130.json)

- **H2 QNLI 表格全量回归**。单元格及开发集、测试集的归属修复通过 515 个模块、11,002 项检查，保留全部 11,001 项基线。 [全量回归](deep-research-evidence/research-h2-glue-split-cells-full-loopback-20261130.json)

- **H2 QNLI 独立留出题**。BERT v2 与 RoBERTa v1 首轮只运行一次，共 15 次请求、58,238 Token、约 93 秒，保留部分结果判定。两处已发布引文均与固定版本 PDF 匹配。两项分数都进入了写作输入，但缺少结构化单元格，两篇各自的结果均被留空，联合判断也未完整解释设置差别。新版核对原 PDF 绘制列、行和开发集、测试集分段，将 BERT 表1的 92.7 与 RoBERTa 表5测试榜单的 98.9 分别作为结构化取证送入单篇与联合写作，拒绝替换成开发集数值。回放未追加生成或改判，仍须复验设置条件的覆盖与完整交付。 [冻结题](DEEP_RESEARCH_BERT_ROBERTA_QNLI_HOLDOUT_20261130.json) · [取证预检](deep-research-evidence/h2-bert-roberta-qnli-preflight-20261130.json) · [首轮和表格回放](deep-research-evidence/h2-bert-roberta-qnli-first-and-glue-replay-20261130.json)

- **H5 审核绑定全量回归**。修复因素操作和指标状态的审核绑定后，515 个模块共 11,000 项离线检查通过，保留全部 10,999 项基线。 [全量回归](deep-research-evidence/research-h5-design-bindings-full-loopback-20261130.json)

- **H5 固定轮数预算**。原 Cutout/mixup 草稿把 50,000 个样本按每批 128 且保留尾批算为 392 批，实际为 390 个满批加 1 个 80 样本尾批。每批一次更新、50 轮时是每组每种子 19,550 步，草稿写成 19,600 步。新版校验声明的整轮训练参数和预算，复审会独立复算。将原参数转录为结构化夹具后，错误预算被拒绝，正确预算通过，三批审核的目标与证据均保留。515 个模块的 11,001 项离线回归通过，保留全部 11,000 项基线。 [预算回放](deep-research-evidence/h5-cutout-mixup-epoch-budget-replay-20261130.json) · [全量回归](deep-research-evidence/research-h5-fixed-epoch-budget-full-loopback-20261130.json)

- **H5 独立留出题**。冻结 Cutout v2 与 mixup v2 的 CIFAR-10 四组实验设计。题面明确双开组的增强次序和标签、配对预算、效应与判据。隔离应用从各自原 PDF 取到 Cutout 第 4 页的训练遮罩和 mixup 第 3 页的同权重插值及批内配对。真实首轮只执行一次，8 次请求、43,370 Token、约 120 秒。事实批通过，设计批的模型返回八项通过，但五处绑定使用了整个因素操作或指标状态列表，被旧版硬检查拒绝。首轮保持未定。新版只展开声明过的操作和参数，指标状态列表仅能作为辅助绑定，仍需提供实质设计字段。原始两批离线重放通过，已到达未执行的要求审核批，未追加模型调用。 [冻结题](DEEP_RESEARCH_CUTOUT_MIXUP_FACTORIAL_HOLDOUT_20261130.json) · [取证预检](deep-research-evidence/h5-cutout-mixup-preflight-20261130.json) · [首轮和审核回放](deep-research-evidence/h5-cutout-mixup-first-and-design-bindings-replay-20261130.json)

- **H2 全量离线回归**。CIFAR 分类错误率取证修复通过 515 个模块、10,999 项检查，上一版 10,998 项全部保留。尚需一次独立的真实比较验证。 [全量回归](deep-research-evidence/research-h2-cifar-classification-columns-full-loopback-20261130.json)

- **H5 检查点固化**。新版草拟和修订要求在同一个单调时钟截止时间内完成并固化共享检查点。所有被覆盖步骤在超时时中止，只有截止前固化的完整检查点可以克隆。用 SWA/SGDR 原始方案回放，复审明确核查最后的 `freeze` 步骤，数值和证据审核批次逐字保持一致，预算批次增加 160 字节且仍在原上限内。376 项定向检查和 515 个模块的 10,999 项全量离线检查通过，全部基线用例保留。 [审核输入回放](deep-research-evidence/h5-swa-sgdr-checkpoint-deadline-replay-20261130.json) · [全量回归](deep-research-evidence/research-h5-checkpoint-deadline-full-loopback-20261130.json)

- **H5 数据划分预检**。校验官方 CIFAR-10 Python 归档后，逐张对比 50,000 张训练图和 10,000 张测试图的原始像素哈希，跨划分完全相同的图像数为零，两组类别计数符合规范。SWA/SGDR 原草案对应的精确重复停止条件未触发。此次不评估近重复，也没有运行实验训练或修改首轮判定。 [预检证据](deep-research-evidence/h5-swa-sgdr-cifar10-input-preflight-20261130.json)

- **H2 多论文比较**。DenseNet 与预激活 ResNet 的独立首轮返回部分报告，OpenAI 17 次请求消耗 71,980 Token。取证阶段读到了 ResNet 的表 4 和表注，但写作输入只保留了表 3。接入按论文归属和物理页保留用户指定表格的逻辑后，原始证据回放将表 4 的三段原文同时放回单论文和联合写作输入，定向回归 258 项通过。首轮判定保持部分完成。 [实测记录](deep-research-evidence/h2-densenet-preact-cifar100-first-live-20261130.json) · [输入回放](deep-research-evidence/h2-densenet-preact-requested-table-replay-20261130.json)
- **H5 实验设计**。教师标签平滑与蒸馏温度的冻结首轮共 6 次请求，消耗 27,811 Token。草稿为教师与学生两个训练步骤重复分配同一单次预算，未通过结构检查。新版明确不同训练步骤、共享检查点与各组训练的预算归属。零调用回放仍拒绝原草稿，新请求在原容量内保留 13 段证据。独立验收仍待完成。 [冻结定义](DEEP_RESEARCH_DISTILLATION_TEMPERATURE_FACTORIAL_HOLDOUT_20261130.json) · [首轮与输入回放](deep-research-evidence/h5-distillation-temperature-first-and-budget-replay-20261130.json)
- **H2 新留出题**。Wide Residual Networks 和 PyramidNet 首轮返回部分结果，15 次 OpenAI 请求消耗 70,887 Token。正确数值已进入两篇各自的写作输入。PyramidNet 分栏没有生成结论，WRN 修订稿引用的表格没有直接标明百分比。零调用回放加入同一论文图 2 的明示百分比后，19.25% 通过数字预检，替换为 19.24% 仍被拒绝。两篇的结构化行和单位绑定、同一表中两个模型的核验均待完成。 [首轮与数字核验](deep-research-evidence/h2-wrn-pyramidnet-protocol-first-live-20261130.json)
- **H5 新留出题**。SWA 与 SGDR 首次验证共 14 次 OpenAI 请求、73,764 Token，结果未定。草稿通过预算结构检查，为共同前半程和两条后半程分别设置预算，四组复用检查点。修订后的科学审核 17 项通过 16 项，剩余项是连续墙钟上限，复审遗漏了预算区间已覆盖的两条后半程。新版在相关审核批次明确给出起止步骤和区间内的拟合步骤。零调用回放保留原方案、证据和首轮判定。 [冻结定义](DEEP_RESEARCH_SWA_SGDR_CHECKPOINT_FACTORIAL_HOLDOUT_20261130.json) · [首轮与复审回放](deep-research-evidence/h5-swa-sgdr-first-and-clock-review-replay-20261130.json)
- **全量回归**。H5 预算分配修复后，10,997 项离线研究回归通过，保留上一版全部 10,996 项用例。 [全量回归](deep-research-evidence/research-h5-fit-budget-scope-full-loopback-20261130.json)
- **H2 表格取证**。PyramidNet 表 4 的 CIFAR-100 百分比列已接入应用取证。原始任务离线回放在单篇和联合写作输入中都保留了 Wide ResNet 的 20.50 与瓶颈型 PyramidNet 的 16.35±0.24，交换行值会被拒绝。原题保持部分完成。 [应用回放](deep-research-evidence/h2-pyramidnet-classification-table-runtime-replay-20261130.json)
- **H5 定向复审**。复审使用一次输入计数与一次审核请求，新增 10,762 Token。审核识别了两条后半程都在墙钟区间，仍认为固化检查点时的超时中止条件不够明确，并把跨数据划分的重复检查列为待核。首轮判定保持未定。复审修复后的 10,998 项全量离线回归通过。 [定向复审](deep-research-evidence/h5-swa-sgdr-counted-clock-design-recheck-20261130.json) · [全量回归](deep-research-evidence/research-h5-review-clock-scope-full-loopback-20261130.json)

指定章节取证修复后，10,913 项离线回归全部通过。用 CacheGen 的原始材料回放，§4.3 的两段正文均进入综合输入，仍使用原有 12 个读取名额。新留出的 SwiftKV v1 首轮从空任务取得精确版本全文，§3.2 与 §3.3 均进入综合。OpenAI 共 11 次请求，消耗 43,260 Token，用时约 69 秒。报告只交付了 SingleInputKV，H3 独立验收仍未通过。核验将草稿中的章节和页码当成实验数字，导致 AcrossKV 被驳回。修复后的离线回放接受同一份修订草稿的两条结论进入语义核验，并继续阻止引用外的章节。尚需核对完整发布结果。 [离线回归](deep-research-evidence/research-h3-pinned-section-routing-native-full-20261129.json) · [CacheGen 回放](deep-research-evidence/h3-cachegen-section-routing-replay-20261129.json) · [SwiftKV 首轮及硬核验回放](deep-research-evidence/h3-swiftkv-first-live-20261129.json)

## 2026-11-29 发布门槛核对

对 LoRA+ / rsLoRA 的原草案只请求一次设计复核，9,768 Token、约 17 秒，8 项检查通过 7 项，包括条件效应。未通过项涉及基座模型和分词器的具体身份或可执行选择规则。生成阶段加入资产身份要求后，复用原材料回放保留 7 条必需证据和两个指标域，输入 31,936 字节，10,925 项完整离线回归通过。H5 仍待独立验收。 [H5 单批复核及新生成输入](deep-research-evidence/h5-loraplus-rslora-scoped-design-recheck-20261129.json) · [资产身份全量回归](deep-research-evidence/research-h5-prepared-asset-identity-full-20261129.json)

NeRF v1/v2 用于开发版的版本对照取证。第 10 页表 1 的单线表头布局已可从 PDF 验证。通过正常任务检索回放，两版均返回 Real Forward-Facing 的 LLFF 和 Ours 两行，绑定到对应版本、文件哈希及表号。PSNR 和 LPIPS 维持原值，Ours 的 SSIM 从 0.935 变为 0.811，LLFF 从 0.909 变为 0.798。43 项定向检查通过，零模型调用。H4 独立留出题仍待验收。 [修复前取证预检](deep-research-evidence/h4-nerf-version-table-admission-20261129.json) · [修复后取证回放](deep-research-evidence/h4-nerf-versions-plain-triplet-dev-20261129.json)

K-Planes 两版的开发回放验证了带数据集分组的效率表。表 3 中同名方法按原 PDF 分组边界限定，NeRF 静态合成数据集的两行保持各自的 PSNR、SSIM、训练时间、参数量、表号及版本。新版通过 515 个模块的 10,927 项全量离线回归，保留 10,925 项基线。 [开发回放](deep-research-evidence/h4-kplanes-sectioned-efficiency-dev-20261129.json) · [全量回归](deep-research-evidence/research-h4-sectioned-efficiency-native-full-20261129.json)

NerfAcc 独立 H4 题只执行一次，12 次生成、49,992 Token、98 秒，返回部分结果。六处已发布引文分别在两份原稿的第 4 页和第 11 页逐字核对。答复缺少更新稿摘要的总体加速范围和实验硬件、论文与软件版本的区分，以及两项说法的可比性判断。原计划将两个单稿取证子问题都要求两份稿件提供证据，首稿核验还将两个 arXiv 标识误判为实验数值。保留首次未通过判定，按保存的计划和证据复现两个问题，无需重发本题。 [独立题冻结](DEEP_RESEARCH_NERFACC_CONDITIONS_HOLDOUT_20261129.json) · [首轮结果和原文审核](deep-research-evidence/h4-nerfacc-conditions-first-live-20261129.json)

用 NerfAcc 首轮保存的规划响应及固定 PDF 回放，两个单稿子问题分别绑定到正确的文件，跨稿矛盾核查保留两份文件。首稿中两条包含 arXiv 版次号的陈述通过数值预检，替换为错误的版次仍被拒绝。122 项定向检查通过，模型调用为零。另将同一批历史证据按修复后的规划重新送入综合节点的组包，发现旧稿的工具软件版本、更新稿总体加速区间和 RTX A5000 条件仍未进入 24 KB 综合输入。该问题仍需在证据分配阶段验证。 [计划、数值和综合输入回放](deep-research-evidence/h4-nerfacc-owned-revision-replay-20261129.json)

版本绑定与数值修复通过 515 个模块的 10,937 项全量回归。新版把用户要求的跨版本训练结果和原文条件作为一组证据分配。用遗留 NerfAcc 证据回放实际综合节点，旧稿工具版本、两稿的硬件、更新稿的总体加速区间均进入 23,905 字节的综合请求，未增加 24,000 字节上限。126 项定向回归通过，零模型调用，首轮独立判定保持未通过。 [版本绑定全量回归](deep-research-evidence/research-h4-owned-revision-binding-native-full-20261129.json) · [综合节点回放](deep-research-evidence/h4-nerfacc-runtime-production-packet-20261129.json)

Zip-NeRF v1 与 v3 的独立首轮只执行一次，9 次生成、33,024 Token、126 秒，结果未定。综合请求的 23,913 字节中包含两版第 7 页的训练段落，草稿正确写出相对于 mip-NeRF 360 的 22 倍和 24 倍。硬核验误把引文页码当成测量值，也未解析原文连写的 `trains22×`。两条原始草稿陈述在隔离原型中通过数值预检，替换成错误页码或倍数时仍被拒绝。原型尚未接入，跨版本判断的语义审核和发布未通过，保留首次结果。 [Zip-NeRF 冻结题](DEEP_RESEARCH_ZIPNERF_REVISION_RATIO_HOLDOUT_20261129.json) · [首轮结果和原文回放](deep-research-evidence/h4-zipnerf-ratio-first-live-20261129.json)

跨版次证据分配通过 10,941 项完整离线回归。其后的引用核验修复已接入应用，通过 246 项定向回归。Zip-NeRF 首轮两条事实陈述进入语义核验的确定性检查，错误页码、版次、倍率或伪造 PDF 版本戳仍被拒绝。重放第三条的原始审核响应时，“两次测量条件是否相同”按两版引文之间的条件对照处理，新增“论文进行了两次测量”的无依据数量仍被拦截。零模型调用，未补做两条事实的语义核验或报告发布，首轮保持原判。 [证据分配全量回归](deep-research-evidence/research-h4-revision-runtime-packet-native-full-20261129.json) · [校验与审核回放](deep-research-evidence/h4-zipnerf-production-locator-diagnostic-replay-20261129.json)

新的 H3 留出题已冻结 LazyLLM v1 的 §3.2。从空任务查找正文，用第 4 至 6 页解释剪掉的 token 怎样重新参与解码，以及普通 KV 缓存和 Aux Cache 各自保存与复用什么。独立首轮从空任务完成一次检索和一次全文下载，arXiv v1 文件哈希与冻结评审件一致。结果为部分完成，10 次模型调用、40,146 Token、93 秒。发布了 token 可重新选回的解释，Aux Cache 的存储和恢复流程未发布。首稿附带无来源的页码核验过程陈述，修订稿去掉该陈述后又因第 5–6 页被当作测量数字而遭拒。保留首轮判定，未复测。 [LazyLLM 首轮记录](deep-research-evidence/h3-lazyllm-aux-cache-first-live-20261129.json) [LazyLLM 冻结题](DEEP_RESEARCH_LAZYLLM_AUX_CACHE_HOLDOUT_20261129.json)

Zip-NeRF 引用校验修复通过 10,948 项完整离线回归。随后接入 LazyLLM 暴露的页码范围修复，范围内每一页都必须有当前陈述的同版本全文引文，缺页和虚构数量仍被拦截。155 项定向回归通过，随后 10,955 项全量离线研究回归通过。 [页码范围全量回归](deep-research-evidence/research-h3-page-range-native-full-20261129.json)离线重放把原修订稿送入语义核验前的候选集合，尚无新的语义核验或报告发布结果。 [完整离线回归](deep-research-evidence/research-h4-owned-locators-diagnostics-native-full-20261129.json) · [页码范围回放](deep-research-evidence/h3-lazyllm-page-range-diagnostic-replay-20261129.json)

LazyLLM 的原始综合稿已写出缓存机制，查阅过程的断言来自新手改写。新版本用原始模型回复回放，对加入过程断言的单条解释保留原稿，同轮另一条有效改写照常保留。273 项定向回归通过，原机制解释通过确定性预检。没有新模型调用，原始首轮仍为部分完成。 [改写回放记录](deep-research-evidence/h3-lazyllm-audience-provenance-replay-20261129.json)

新的 H3 留出题冻结 HyDE arXiv v1 第 3.2 节。任务要求从空材料取得原文，用 300 字区分生成的假想文档、它在向量检索中的作用及可作为依据的真实文档。原始 PDF 第 3、4 页及哈希已核对，空任务预检通过，未执行真实检索或生成。 [HyDE 冻结题](DEEP_RESEARCH_HYDE_PROVENANCE_HOLDOUT_20261129.json) · [空任务预检](deep-research-evidence/h3-hyde-provenance-preflight-20261129.json)

HyDE 独立首轮从空任务实际检索并下载固定版本全文，8 次生成、28,557 Token、62 秒。报告正文 186 字符，两条结论通过应用的语义和覆盖审核，两处引文与 PDF 第 3、4 页一致。报告解释了假想文档的作用、向量检索和为什么生成文字不能作事实证据。独立冻结评分另有一项要求解释有损编码的作用及边界，正文引文已包含这段机制，但发给应用的题面未明确要求解释编码损失，报告也未覆盖。应用结果记为完整，独立首轮保留部分通过；不因隐藏评分项追加重跑或修改通用规划。 [HyDE 首轮证据](deep-research-evidence/h3-hyde-provenance-first-live-20261129.json)

新的 H2 留出题固定 MobileNetV2 v4 表 4 与 MobileNetV3 v5 表 3。题面明确要求各自的 Top-1、Pixel 1 延迟与实验设置，并要求根据 V3 同表判断取舍。已逐项核对评分要求有题面原句、两份评审 PDF 与历史查重，以及仅有这两份材料的隔离任务预检。预检未调用模型。 [H2 冻结题](DEEP_RESEARCH_MOBILENET_MATCHED_LATENCY_HOLDOUT_20261129.json) · [隔离预检](deep-research-evidence/h2-mobilenet-matched-latency-preflight-20261129.json)

MobileNet H2 首轮共 17 次模型生成、82,107 Token、163 秒，终态部分完成。保存了 V3 表 3 的测速条件，三处引用逐条核对到同一固定版本的物理第 6 页。首轮的 69 条材料证据均未绑定表格单元格，综合输入中也没有结构化表。离线定位到 V2 第 7 页的独立 CPU 列，以及 V3 第 6 页并排的浮点表和量化表，目标行在 PDF 原始绘制坐标中均可定位。首轮判定保留，未追加模型重试。 [首轮记录](deep-research-evidence/h2-mobilenet-matched-latency-first-live-20261129.json)

新手改写修复通过 515 个模块共 10,958 项全量离线回归，10,955 项基线全部保留。MobileNet 表格缺口已修复，通过 297 项定向测试。使用原运行计划、原 PDF 和真实读取节点回放，联合综合输入为 22,535 字节，同时包含 V2 原表及 V3 浮点同表两行；旁边的量化表未混入。六个数值与具体行列一一核对通过，替换的错误值被拒绝。首轮仍为部分完成，回放未调用模型。 [改写全量回归](deep-research-evidence/research-h3-reader-provenance-native-full-20261129.json) · [分类表格回放](deep-research-evidence/h2-mobilenet-classification-table-replay-20261129.json)

分类表格修复通过 515 个模块共 10,959 项全量离线回归，10,958 项基线全部保留。候选交付检查还通过了前端构建、502 项前端单测、6 项深度研究浏览器检查和 171 项 Java 测试，生成了独立的 Java 安装包。Compose 已显式接入验收所用的比较和四组实验配置，三个研究入口默认关闭。取当前研究卷的断网副本完成新版入口关闭、开启、两条新操作去重及回退重启，500 条既有运行身份及状态一致，19 个未决暂停仍无法恢复，抽查 5 份报告的正文和版本一致。此次没有模型调用和正式环境切换。 [分类表格全量回归](deep-research-evidence/research-h2-classification-device-latency-native-full-20261129.json) · [候选交付与回退](deep-research-evidence/research-compose-profile-and-release-candidate-20261129.json)

新的 H3 留出题固定 ColBERT v1 第 3.3、3.4 节。题面明确询问文档向量何时计算和存储、MaxSim 怎样匹配及合成分数，以及省去了哪个环节的重复计算。逐项核对评分要求与题面，第 5 页原文、PDF 哈希和历史查重均已验证。空任务冷缓存预检通过，未调用模型和外部取证。 [冻结题](DEEP_RESEARCH_COLBERT_LATE_INTERACTION_HOLDOUT_20261129.json) · [预检](deep-research-evidence/h3-colbert-late-interaction-preflight-20261129.json)

ColBERT 独立首轮从空任务实际发现并下载固定版本，16 次生成、65,354 Token、112 秒，应用返回完整报告。172 字符的正文回答了三项要求；四处引文对照同一版 PDF 第 5 页核对一致。依冻结标准逐项核查内容通过，人工发布签核待完成。首稿的三条机制陈述均通过事实审核，额外修订由来源范围覆盖项引起。随后在隔离工作区重放同一正文，重复投递只保留一条助手消息与一套原稿和可编辑版本，重启找回，原 PDF 字节一致，跨任务下载被拒绝。交付复验未调用模型或写入正式工作区。 [首轮原文核查](deep-research-evidence/h3-colbert-late-interaction-first-live-20261129.json) · [隔离交付](deep-research-evidence/h3-colbert-workspace-delivery-20261129.json)

ColBERT 的首稿已通过事实核验，额外修订和复核共用 5 次调用、23,686 Token。新版对明确请求版本、正文页和访问范围的项目，允许同一条已核验陈述同时绑定正文和应用显示的来源标签。原首稿和原审核回复的离线回放中，仅为这个定位项补上已显示的全文标签即可通过。错误页码、错误版次、摘要冒充全文和不同陈述拼接仍被拒绝。147 项定向测试通过，本轮未追加真实模型调用。 [定位与来源标签回放](deep-research-evidence/h3-colbert-coordinate-access-replay-20261129.json)

新留出 H5 使用冻结的 LoRA+ v1 与 rsLoRA v1，运行 9 次 OpenAI 请求，54,997 Token，用时约 129 秒，终态未定。应用取到两篇方法正文，离线核对 15 处第 11 页和第 3 页原文片段。草案生成四组配置，但科学审核认为缺少条件效应。核对代码发现报告原本会从四组自动写出这些条件效应，审核请求未包含该计算规则，修订又试图加入结构不允许的对比行。新版让审核和报告共用条件效应定义，保留三个固定对比项。原始资料离线回放保留全部审核项，最长输入 31,870 字节，旧任务的审核请求逐字一致。289 项定向测试通过。首轮仍未通过，未追加模型调用。 [冻结题](DEEP_RESEARCH_LORAPLUS_RSLORA_FACTORIAL_HOLDOUT_20261129.json) · [首轮及输入回放](deep-research-evidence/h5-loraplus-rslora-first-live-20261129.json)

带实际版本和嵌套章节定位的源码通过 10,920 项全量离线回归。随后冻结的 LayerSkip v1 从空任务取得哈希一致的全文。首轮 11 次 OpenAI 请求，37,815 Token，用时约 63 秒，结果仍为部分报告。正文第 8 页的两处引文核对一致，并正确解释草稿与核验所用的层。不一致处理未发布。原初稿给出了版本、页码及该处理规则，但新手改写删掉页码并声称未提供页码，审核说明又将“下一个核验 token”当成新增数量。修复后用同一草稿、改写和审核响应离线回放，保留已核对的定位，两条结论通过硬核验，原不一致处理的审核返回通过。127 项定向测试通过。此次未追加模型调用，未改判 H3。 [冻结题](DEEP_RESEARCH_LAYERSKIP_EXTERNAL_HOLDOUT_20261129.json) · [全量回归](deep-research-evidence/research-h3-source-coordinates-native-full-20261129.json) · [真实首轮及修复回放](deep-research-evidence/h3-layerskip-first-live-20261129.json)

论文定位核验修复通过 10,918 项全量离线回归。将 SwiftKV 原始输入重放后，确认第 4、5 页本来就在证据行中，缺失的是来源表中的实际修订号。新综合输入在同一证据窗口提供版本、物理页和各自主张的引用规则，保留两节正文。63 项定向测试通过。备用独立题 LayerSkip v1 已通过公开 PDF 哈希与第 8 页两节正文定位核对，嵌套章节的相邻小节误引被测试拒绝。本次只有公开资料读取及本地回放，仍待独立题冻结和真实报告验收。 [定位修复全量回归](deep-research-evidence/research-h3-pinned-locator-verification-native-full-20261129.json) · [综合输入和下一候选的取证](deep-research-evidence/h3-source-coordinates-and-nested-transport-20261129.json)

| 项目 | 已核对的证据 | 仍需完成 |
| --- | --- | --- |
| D2 双论文比较 | 固定题实测得到六条通过核验的结论，首次发布因正文超长丢失两条综合结论。用同一批结论重放修复后的发布节点，完整报告为 491 字。已逐条核对 6 处引文和 14 个表格单元格，并通过隔离服务交付和重启找回。 | 固定开发案例已覆盖实测、同表取舍和跨论文可比性。H2 独立留出及正式上线按各自门槛验收。 [原始部分发布](deep-research-evidence/d2-per-paper-length-fallback-live-20261129.json) · [完整发布与交付重放](deep-research-evidence/d2-display-dedup-complete-20261129.json) |
| D3 四组实验 | 剪枝与 SH 降阶的原冻结题已在一次空运行中通过 17 项科学检查和无缺口整答审核，保存完整报告。5 条报告引用和 8 条科学审核引用均在两篇固定 PDF 的物理页核对通过。同一正文已通过隔离工作区交付、去重和重启找回。 | 保留开发案例的验收证据。新的 H5 留出题及生产切换仍待验收。 [冻结原题](DEEP_RESEARCH_ACCEPTANCE_CASES_20261012.json) · [原题完整回执](deep-research-evidence/d3-alpha-scope-original-complete-20261129.json) |
| DR4 外部研究 | 空材料开发运行发现三篇公开论文，一篇下载并加入任务，另两篇保留摘要。当前候选源码又在隔离 Docker 容器内通过系统代理检索并解析同一固定版本 PDF 的 13 个页面。 | 正式独立报告的发现、取证、生成与人工核对。 [容器外部取证](deep-research-evidence/dr4-container-system-proxy-20261129.json) · [材料交付](deep-research-evidence/dr4-public-acquisition-and-material-replay-20261129.json) |
| DR5 交付与恢复 | 隔离 Java/Python 入口关闭、重启读取和重新开启通过。Chromium 复验引文跳转、编辑与刷新。新候选在停机研究卷的断网副本上关闭入口启动，500 个运行状态和记录数一致，19 个未决暂停均拒绝恢复，抽查的 5 份报告与原正文一致。 | 正式流量切换及回退，以及第 19 节规定的内容与独立验收。 [候选入口回退](deep-research-evidence/publication-integration-dr5-joint-context-candidate-rollback-20261129.json) · [当前卷副本回退](deep-research-evidence/current-cold-volume-candidate-rollback-20261129.json) |

保留 D1-v27 与 D5-v14 的原范围通过结论。H6 的五项故障验证是隔离运行的工程证据。独立题沿用首次结果，已知样例的后续复测保留开发验证身份，继续用第 19 节核对发布。 [D1-v27](deep-research-evidence/D1-v27-diagnostic-20261018.json) · [D5-v14](deep-research-evidence/D5-v14-diagnostic-20261018.json) · [H6](deep-research-evidence/h6-fault-chain-first-20261112.json) · [独立结果示例](deep-research-evidence/dmc-h3-real-audit-publication-and-handoff-20261128.json)

与 RoboGSim 首轮使用相同应用源码的 H1 修复版通过 514 个模块的 10,895 项全量离线回归。10,889 项历史基线全部保留，失败、错误和跳过均为零。 [全量回归](deep-research-evidence/research-h1-goal-location-native-full-20261129.json)

YOLOv9 与 YOLOv10 的取证修复版 `17df8a5ea` 通过 515 个模块的 10,905 项全量离线回归，保留全部 10,895 项基线。随后用 YOLOv6 v3.0 v1 与 PP-YOLOE v1 定位并修复下置表题的解析缺口。应用从原 PDF 第 4 页表 2 和第 5 页表 4 提取带列条件的基准数据，两张表在联合综合输入中均保留，输入 23,953 字节。YOLOv6-L 的常规 AP、自蒸馏 AP、两种 batch 的 FPS 和 batch=1 延迟分别保留。PP-YOLOE-l 的 V100 测速列保留各自精度与 TensorRT 条件。172 项定向测试通过。两篇用于修复和离线回放，独立验收仍需新的固定案例与真实报告。 [全量回归](deep-research-evidence/research-h2-comparison-context-native-full-20261129.json) · [下置表题应用回放](deep-research-evidence/h2-captioned-protocols-app-replay-20261129.json)

下置表题版本 `448917cdb` 通过 515 个模块的 10,907 项离线回归，保留全部 10,905 项基线。新的 YOLOX v1 与 RTMDet v1 独立题只执行一次，真实模型调用 16 次、79,490 Token、约 123 秒，保存为部分结果。9 处已发布引文均核对到固定版本的物理页。报告保留了训练控制和摘要中的 FPS，遗漏了 YOLOX 主表对应数据以及 RTMDet 同表的完整取舍。联合输入有 RTMDet 两行数值，但遗漏了 NMS 不计时的段落。原始草稿中的两项差值被当作直接报告数字，原表 AP 的单位仅在表头出现，四个数字在核验时被拒绝。保留首次未通过判定，待离线验证同表列单位、推导数字与计时边界能否一起流转。 [新版全量回归](deep-research-evidence/research-h2-captioned-protocols-native-full-20261129.json) · [新冻结题](DEEP_RESEARCH_RTMDET_YOLOX_BENCHMARK_HOLDOUT_20261129.json) · [独立首轮回执](deep-research-evidence/h2-rtmdet-yolox-first-live-20261129.json)

在 `8723ec991` 用首次运行留存的真实计划和两份固定 PDF 回放取证。物理页表头为 RTMDet 的 AP 数值建立了百分比单位，YOLOX 表 6 保留独立的 V100 测速列。两张原表和单独引用的 batch=1、NMS 不计时原文一起进入 23,994 字节的联合综合输入。手写核验探针以四个原表单元格和计时引用通过确定性预检，另一个把可复算差值写成作者报告数据的探针被拒绝。补齐了当前 pypdf 版本的 Form 参数转发，覆盖图文嵌套与遍历上限。218 项相关回归通过，调整最后的生成提示后重跑 66 项相关用例通过。此次未调用模型，H2 首次结论保持未通过。 [表格与计时回放](deep-research-evidence/h2-first-benchmark-structure-replay-20261129.json)

`8723ec991` 的 515 个模块共 10,911 项离线回归全部通过，10,907 项基线全部保留。新 H3 题首次从空任务经系统代理发现并下载 CacheGen v1，全文哈希和固定评审件一致。单次运行发起 9 次模型请求，消耗 36,573 Token，用时约 58 秒，终态为未定，零条结论获准发布。应用取得了第 8 页控制器正文，但读取筛选遗漏了描述预算档位与原文重算的片段。用相同已获取片段执行独立的强制读取探针，两处原文均通过逐字提取，追加请求和模型调用为零。首轮验收保持未通过，下一项修复定位在外部全文的片段选择。 [全量回归](deep-research-evidence/research-h2-detection-benchmark-binding-native-full-20261129.json) · [冻结题](DEEP_RESEARCH_CACHEGEN_EXTERNAL_HOLDOUT_20261129.json) · [真实首轮和读取探针](deep-research-evidence/h3-cachegen-first-live-20261129.json)

### 固定案例的发布证据

| 案例 | 已查证结果 | 发布前仍需核对 |
| --- | --- | --- |
| D1 | 历史聚焦题通过内容核查。 [原报告](deep-research-evidence/D1-v27-diagnostic-20261018.json) | 候选版本的研究边界与引文继续纳入回归。 |
| D2 | 单次实测 13 次生成、70,259 Token、约 120 秒，使用任务内材料。原有 625 字超限发布仍保留为部分结果。新版将已在正文列明的原表测量收入来源详情，保留六条原结论和整答核验，正文 491 字。隔离 HTTP 可读取机器存档、可编辑版本及原 PDF，重复交付被拦截。 [发布回执](deep-research-evidence/d2-display-dedup-complete-20261129.json) · [修复版全量回归](deep-research-evidence/research-publication-display-native-full-20261129.json) | 发布修复版的 514 个模块共 10,889 项离线回归全部通过。此处验证真实生成结果经离线重放完整交付，H2 与正式部署验收仍待完成。 |
| D3 | 原冻结题完整产出四组实验方案，科学与整答审核通过。已核对四组及损失、主效应与交互权重，交付后重启找回正文。 [实测与交付](deep-research-evidence/d3-alpha-scope-original-complete-20261129.json) | 这是固定开发案例的结果。H5 独立留出、正式上线与回退仍按原设计验收。 |
| D4 | 历史固定题内容核查通过，保留泛化证据不足。 [案例记录](DEEP_RESEARCH_ACCEPTANCE_STATUS_20261015.json) | 候选版本继续验证未知边界和预算停止。 |
| D5 | 历史限定追问题通过内容核查。 [原报告](deep-research-evidence/D5-v14-diagnostic-20261018.json) | 发布候选中的材料复用、补查和新增主张复核。 |
| D6 | 取消、迟到响应、未知调用和发布去重已有离线与隔离验收。 [故障与恢复](DEEP_RESEARCH_ACCEPTANCE_STATUS_20261015.json) · [入口恢复](deep-research-evidence/publication-integration-dr5-rollout-reopen-20261129.json) | 正式环境的切换、回退及历史数据保持。 |
| H1 | RoboGSim v2 冻结独立题首轮通过。225 字完整报告解释了固定高斯地图后如何定位相机，以及如何绕物体中心变换。两条结论及引文均核对到 PDF 第 5 页。同一报告已在隔离工作区保存、编辑并在重启后找回，原版和编辑版均可读取。 [冻结题](DEEP_RESEARCH_ROBOGSIM_EXPLANATION_HOLDOUT_20261129.json) · [首轮验收](deep-research-evidence/robogsim-h1-first-complete-20261129.json) | 本例 11 次生成、44,375 Token、64 秒，交付复验零模型调用。GaussNav v3 的原独立验收仍为未通过，定位证据修复有单独的离线节点回执。 [GaussNav 首次结果](deep-research-evidence/gaussnav-h1-first-frozen-20261129.json) · [应用节点回放](deep-research-evidence/gaussnav-h1-application-synthesis-replay-20261129.json) |
| H2 | YOLOv9 v1 与 YOLOv10 v1 独立题首轮因规划摘录不符合校验停在取证前。新版沿用首轮规划响应通过校验，应用节点从原 PDF 重放，两篇表 1 和五段原文一起进入联合综合。原文覆盖 PGI 梯度与推理主分支、YOLOv10 推理只留一对一头，以及 T4 / TensorRT FP16、COCO 验证集平均和 I/O 排除条件。联合输入为 23,983 字节，240 项相关回归通过。 [首轮与规划回放](deep-research-evidence/yolo-h2-first-and-plan-replay-20261129.json) · [表格与正文应用回放](deep-research-evidence/yolo-h2-full-context-application-replay-20261129.json) | 保留原首轮未通过判定。本轮重放使用零模型调用，新的冻结题真实首轮仍待完成。 [以往检测独立结果](deep-research-evidence/h2-detection-cold-first-20261129.json) · [FSGS/DNGaussian 首次回执](deep-research-evidence/h2-sparse-view-cold-first-20261129.json) |
| H3 | ColBERT v1 独立首轮完成实际检索、全文获取、原文核查和内容评分，隔离工作区保存及重启找回通过。 [首轮核查](deep-research-evidence/h3-colbert-late-interaction-first-live-20261129.json) · [隔离交付](deep-research-evidence/h3-colbert-workspace-delivery-20261129.json) | 保留历史样例首次结果，ColBERT 人工发布签核及正式切换仍待完成。 [Prompt Cache 首轮与修复](deep-research-evidence/h3-access-and-timing-replay-20261129.json) |
| H4 | LoRA 首次独立执行保留未确认调用。MCMC Gaussian Splatting v1 和 v3 的新留出题首轮用 8 次生成、40,169 Token、70 秒，未发布通过核验的主张。两版表页都已检索到，v3 完整匹配片段未进入综合输入。新版离线复验从原 PDF 取得两版同一数据集、同为随机初始化的结构化表行，按一个完整证据组供给综合阶段。指定四项中只有作者方法的 PSNR 从 29.58 变为 29.72。 [LoRA 首次记录](deep-research-evidence/lora-h4-first-real-20261125.json) · [MCMC 首次记录](deep-research-evidence/h4-mcmc-first-live-20261129.json) · [取证和综合输入回放](deep-research-evidence/h4-mcmc-triplet-version-replay-20261129.json) | 保留首次判定。用另一个固定题验收真实版本区分、共同结论和完整成果交付。 |
| H5 | 首次独立执行停在方案响应，未形成可核验实验报告。 [首次结果](deep-research-evidence/dora-h5-first-real-20261125.json) | 新冻结留出题的可执行性、来源支撑和独立核查。 |
| H6 | 冻结的五条工程故障链通过。 [故障矩阵](deep-research-evidence/h6-fault-chain-first-20261112.json) | 发布候选的隔离回归与正式回退核对。 |

§19 的人工内容评分、真实来源边界和正式发布回退仍按各自证据判断。首次独立结果保留原结论，后续若用作调试，应按设计另冻结新题。

共享训练配方候选 `ff8c599b9` 的全量离线复验覆盖 514 个模块，10,840 项全部通过，保留 10,833 项基线用例。失败、错误和跳过均为零，排除了 `live_llm` 用例。 [全量回归记录](deep-research-evidence/research-gaussian-recipe-full-20261129.json)

原冻结 D3 在 `ff8c599b9` 的真实运行中，模型正常结束但返回的 JSON 缺少 8 个必填部分，结构校验拒绝了草稿。新版 `c46c661bd` 为新建的 OpenAI 共享方案启用严格响应结构，本地仍执行完整结构和语义检查。先用合成数据验证真实接口接受该结构，共用 1,987 Token。 [失败回执](deep-research-evidence/d3-shared-recipe-incomplete-response-20261129.json) · [格式验证](deep-research-evidence/d3-openai-strict-transport-smoke-20261129.json)

新版同一冻结题单次真实运行返回全部 13 个顶层字段及 00、10、01、11 四组，进入科学审核。数字证据预检触发一次局部修订，复审有 16 项通过、1 项未决，问题集中在逐像素高斯权重与裁剪、深度相同时的排序，以及 RGB 到球谐直流系数的映射。应用保存了草稿和未定结果。此轮 10 次生成、2 次输入计数、55,332 Token，约 189 秒。仍需固定可独立核对的渲染约定与测试期望值，并完成人工验收。 [双论文真实运行](deep-research-evidence/d3-openai-strict-original-attempt-20261129.json)

`c46c661bd` 的全量回归发现旧结构化规划路径的局部变量遮蔽了同名函数，导致 24 项失败。兼容性修复 `b9c6d435b` 通过 514 个模块的全量复验，10,841 项全部通过，保留全部 10,840 项基线用例，覆盖此前失败的 24 项。 [首次全量回归](deep-research-evidence/research-openai-strict-experiment-full-20261129.json) · [修复后全量复验](deep-research-evidence/research-openai-strict-legacy-recheck-20261129.json)

新版高斯剪枝与球谐消融预检要求在共享训练配方中给出逐像素 alpha 与排序约定、RGB 与球谐直流系数的转换及数值测试向量，或提供可核验的固定实现。用上轮原始草稿离线复现数字与配方缺口后，一次局部修订可处理两项，输入 8,073 字节。合成修订通过本地检查，核验请求保留了新增规则，282 项相关测试通过。真实生成、审核预算准入和独立科学验收仍待验证。 [双问题离线回放](deep-research-evidence/d3-render-numerics-precheck-20261129.json)

`45a2fb5bc` 的固定 D3 真实复测返回 13 个顶层字段与四组方案。共享准备总时钟误用等额匹配，校验在进入科学审核前拦截，终态为失败。共 6 次生成、29,686 Token、115 秒。离线将共享准备预算的约束加入 OpenAI 严格输出结构，新结构拒绝原始预算，原审批标准继续生效。仅改预算匹配方式的夹具通过结构校验，但仍因配方不全被拦截。另以草稿自己的公式核对，黑色高斯叠在黑色背景的期望值应为 0，草稿写成了 0.05。203 项相关测试通过，新结构的接口兼容性与 D3 科学验收待核对。 [真实复测及回放](deep-research-evidence/d3-render-details-budget-mismatch-20261129.json)

OpenAI 已接受新版预算结构，单次合成请求返回了累计共享时钟、原生匹配及正确的单位和范围，消耗 2,202 Token。另为高斯剪枝与球谐消融补充单层 alpha 混合数值预检。离线重放将上轮算术错误转入可计算的测试向量，程序在审核前拦截。一次合成局部修订可同时核对该向量和六条含内部来源代号的论断，输入 17,398 字节，282 项相关测试通过。独立科学验收仍待完成。 [合成接口验证](deep-research-evidence/d3-openai-strict-budget-smoke-20261129.json) · [数值预检回放](deep-research-evidence/d3-alpha-fixture-scoped-precheck-20261129.json)

预算结构版全量回归中，10,841 项通过，PDF 缓存的损坏索引恢复用例失败。失败目录保留了未被替换的索引，独立复跑缓存模块的 22 项全部通过，写入失败的系统原因未复现。下一轮全量复验保留该测试和完整基线。 [预算结构版全量报告](deep-research-evidence/research-d3-strict-preparation-budget-full-20261129.json)

数值预检版 `6dac349d5` 的 514 个模块、10,842 项离线测试全部通过，保留了全部基线用例。前一轮的 PDF 缓存失败用例在这次全量复验通过。 [数值预检版全量回归](deep-research-evidence/research-d3-alpha-fixture-full-20261129.json)

`6dac349d5` 的固定 D3 复测通过四组结构和共享预算校验。预检拦下五条内部来源代号，还把计算正确的带标签 alpha 向量判为格式错误。随后局部修订保留了这些代号，并新增两个未授权参数，结果为「未定」。共 7 次生成、35,106 Token、133 秒。新版允许准确的带标签输入，且局部配方修订只接收指定参数，合并时保留其他设置。离线回放验证了只修来源及同时修算术的两条路径，283 项相关测试通过。 [D3 复测与回放](deep-research-evidence/d3-labeled-vector-and-sparse-recipe-20261129.json)

`09ffa087a` 单次复测仍通过四组结构。预检检出迭代次数表述及配方字段问题，局部修订又尝试新增未获准参数，结果为「未定」。共 7 次生成、32,758 Token、123 秒。新版把可改路径、参数名和参数值类型写入 OpenAI 严格响应结构，同时继续执行原本的本地校验。回放真实回复时，新结构拒绝越界参数，合成修订通过本地预检，333 项相关测试通过。真实接口兼容性和科学审核仍待验证。 [复测与严格结构回放](deep-research-evidence/d3-sparse-recipe-strict-repair-20261129.json)

局部修订版 `09ffa087a` 全量离线回归通过 514 个模块、10,843 项检查，保留全部 10,842 项基线用例。 [全量回归](deep-research-evidence/research-d3-sparse-recipe-full-20261129.json)

严格修订结构 `4a8bba612` 的接口兼容性已用一次合成 OpenAI 请求验证。论断正文、引用列表、受限配方参数三种路径均返回了有效值，共 427 Token。新版双论文复测和独立科学审核仍待完成。 [合成接口回执](deep-research-evidence/d3-scoped-repair-openai-smoke-20261129.json)

`242383f13` 的固定 D3 真正进入科学初审和复审。修订显式设置最大活动球谐阶为 3。复审 15 项通过、3 项未定，涉及留出相机配准、渲染复现细节及峰值计数窗口。运行共 11 次生成、70,847 Token、190 秒，最终保留「未定」。本次走科学反馈修订路径，未触发受限参数修订分支。 [实际复审](deep-research-evidence/d3-scientific-review-execution-boundaries-20261129.json)

新版审核区分评估专用姿态定位和训练用数据，要求待获取材料在使用前有核验与失败停止条件，同时检查显存重置是否早于首笔纳入窗口的分配。离线回放确认旧稿评估准备步骤没有更新训练状态，训练步骤也未读取其产物。仅三项审核标准改变，稿件、引证和其他检查原样保留。新生成包 31,994 字节，初审和复审包均在原上限内。285 项相关测试通过。渲染规则的科学核对与正式审核仍待完成。 [审核标准回放](deep-research-evidence/d3-scientific-review-execution-boundaries-20261129.json)

`efd70bb20` 的 514 个模块、10,845 项全量离线测试通过，保留全部 10,844 项基线。固定 D3 实测初审通过 17 项中的 16 项，留出视图隔离和显存窗口均通过，渲染及 SfM 配置仍待细化。修订后的模型回复把渲染项标记为通过，但其中一条指针引用结构化状态来源，触发绑定校验并中止后续批次。运行保持「未定」，共 11 次生成、1 次输入计数、74,708 Token，服务账本耗时 179 秒。新版只允许将精确状态来源解析为来源类型与 ID，仍要求独立的实质性方案字段。原失败回复离线通过该批绑定检查，末批仍缺失，未形成科学通过。 [全量离线回归](deep-research-evidence/research-d3-execution-boundaries-full-20261129.json) · [实测与绑定回放](deep-research-evidence/d3-execution-boundaries-real-and-state-source-replay-20261129.json)

`60bf4d614` 的隔离回放沿用真实运行中的事实批与保存的修订科学审核回复，仅为未执行的要求审核批提供合成夹具。图随后构建了 28,185 字节的整答审核请求，准备走服务端精确计数。按旧运行停止点计算，最后两次生成前还剩 7 个生成名额和 25,292 Token。实际计数、预算准入以及要求和整答的科学验收仍待真实运行。 [发布路径预检](deep-research-evidence/d3-state-source-release-preflight-20261129.json)

`60bf4d614` 的全量离线回归覆盖 514 个模块、10,846 项通过，保留全部 10,845 项基线。同版的一次真实 D3 运行停在共享配方预检，未进入科学审核。模型修订补齐了缺失字段，但在原本有效的 alpha 数值夹具后追加了说明。新版修订只保留与已校验原值逐字相同的数值前缀，数值改变仍按完整规则校验。回放原修订时，草稿通过预检并构建三批科学审核请求，其中两批需要精确输入计数。真实运行共 7 次生成、32,379 Token、120 秒，结果保持「未定」。 [全量回归](deep-research-evidence/research-d3-state-source-binding-full-20261129.json) · [实测与修订回放](deep-research-evidence/d3-existing-alpha-fixture-repair-replay-20261129.json)

`2326c02a7` 全量离线通过 10,847 项，保留全部 10,846 项基线。原冻结 D3 实测通过配方预检，初审发现克隆时的共同状态一致性与按种子设置恢复顺序未分开。修订后收齐三批科学复审，19 项中 18 项通过。唯一未决项是自定义渲染器的近裁剪、可见性和光栅覆盖未定义到可执行程度。整答审核未调度，结果保持「未定」，累计 11 次生成、3 次输入计数、74,946 Token、195 秒。新版使生成和紧凑修订都明确要求这些渲染规则。五份保存输入的生成请求均低于 32,000 字节，原运行的修订请求从 30,631 增至 30,735 字节。回放保持原有方案和结论。 [全量回归](deep-research-evidence/research-d3-recipe-echo-full-20261129.json) · [真实复审与渲染规则回放](deep-research-evidence/d3-recipe-echo-science-review-and-render-preflight-20261129.json)

上述修订稿的七项论文论断已复查。九条审核绑定均能在两个固定哈希版本的 PDF 对应物理页找到，包括事实审核使用的前后文。四个实验臂的损失方向、主效应和交互权重与原题要求一致。渲染步骤仍有未解决的执行条件，原运行结果保持不变。 [原页和效应核对](deep-research-evidence/d3-recipe-echo-original-pages-and-contrasts-20261129.json)

`880a7d5fa` 的 10,847 项全量离线检查全部通过。原冻结 D3 的真实初审确认了渲染规则，修订锁定 COLMAP 版本和主要命令后通过全部 16 项科学复审。实际整答审核确认正文连贯，但指出仍有影响结果的重建和定位设置只写为默认值，因此完整报告未发布，运行保持「未定」。共 13 次生成、3 次输入计数、92,031 Token，账本耗时 256 秒。新版生成和科学修订明确要求落实特征、匹配、位姿内点、像素阈值和相机优化等配置。回放的五份生成输入均低于 32,000 字节，紧凑修订请求 31,979 字节。回放沿用原稿，完整验收仍须查证新输出。 [全量回归](deep-research-evidence/research-d3-render-culling-full-20261129.json) · [真实整答审核与配置回放](deep-research-evidence/d3-render-culling-real-final-audit-and-sfm-preflight-20261129.json)

`c114f03f2` 全量离线通过 10,847 项。原冻结 D3 真实初审发现自定义渲染和点颜色获取不够明确，修订后复审指出应说明非黑背景 alpha 样例的验收范围。该回复引用完整操作参数列表，绑定校验中止，整答审核未启动。运行保持「未定」，共 10 次生成、66,473 Token、169 秒。修复允许将该列表转换为其中已声明且类型有效的参数值，并在生成和修订中明确 alpha 样例只用于单独验证混合算子。原回复离线通过绑定检查，原有未决判断仍保留。 [全量回归](deep-research-evidence/research-d3-sfm-config-full-20261129.json) · [真实复测与绑定回放](deep-research-evidence/d3-sfm-config-real-and-alpha-scope-replay-20261129.json)

`cba9f61eb` 全量离线通过 10,848 项，保留全部 10,847 项基线。原冻结 D3 从空运行完成，首稿通过三批科学审核的全部 17 项检查，并通过无缺口的实际整答审核。全程 10 次生成、2 次输入计数、65,493 Token、185 秒，未触发自动修订或外部检索。两篇固定 PDF 的原页复查通过，四组效应权重和评估隔离经本地核对。隔离 Java 工作区中，原稿与可编辑成果的正文哈希均和运行报告一致。重投递没有重复成果，重启后可读回，跨任务文件访问被拒绝。实验保持未执行。 [全量回归](deep-research-evidence/research-d3-alpha-scope-full-20261129.json) · [原题完整验收](deep-research-evidence/d3-alpha-scope-original-complete-20261129.json)

隔离 Java 与 Python 服务验证了研究入口开启、关闭和再次开启。关闭期间，新请求被拒绝且任务内容保持一致。重新开启后，同一请求成功登记，重复提交未创建额外运行，原报告和用户编辑均能找回。演练使用合成报告和独立数据库，未调用模型。正式环境的切换仍需验收。 [隔离开关演练](deep-research-evidence/publication-integration-dr5-rollout-reopen-20261129.json)

原冻结 D3 在 `4d644910e` 单次实测，完整四组草稿已收到。结构校验拒绝了评估准备步骤提前引用的配准工具，以及该步骤读取的可变训练状态。下一版需明确在共享准备中取得并验收工具，评估准备仅读固定的训练参照。此次消耗 6 次模型调用、29,247 Token、约 92 秒，未进入科学审核，未发布，未自动重试。 [真实运行回执](deep-research-evidence/d3-original-factorial-first-current-20261129.json)

`8b9712b0b` 在生成及修订请求中明确了评估工具的准备顺序和固定参照要求。原输入仍保留全部 15 条证据，31,550 字节。原草稿仍被两条检查拒绝，只修正相应依赖的离线夹具通过结构校验。真实复验中，这两条问题未重现，第一次科学审核指出渲染与球谐解码实现未充分固定。一次修订后 17 项检查全部通过，但修订把执行前提和证据边界继续列为未解决设计问题，最终仅保存「结论未定」，没有发布完整方案。此轮 11 次生成、1 次输入计数、74,431 Token，约 182 秒。 [离线回放](deep-research-evidence/d3-original-evaluation-preparation-replay-20261129.json) · [真实复验](deep-research-evidence/d3-original-evaluation-ready-real-20261129.json)

截至评估准备修复 `8b9712b0b`，514 个模块的 10,827 项全量离线测试通过，保留 10,825 项基线用例，零失败、错误和跳过。 [全量回归](deep-research-evidence/research-d3-evaluation-preparation-full-20261129.json)

`4cd13bd97` 明确了修订稿中执行前提、证据边界与未解决设计决策的记录位置。新版的 514 个模块、10,828 项全量离线测试通过，零失败、错误和跳过，保留全部 10,827 项基线用例。隔离回放从修订前的检查点准备 1 次修订、2 批科学复审和 1 次整答审核的请求，已核验的事实批可复用。该检查点已有 8 次生成、46,244 Token 结算，标准预算还剩 10 次生成和 53,756 Token。整答审核请求为 29,212 字节，服务端输入计数及实际预算准入仍待验证。本次没有续跑历史任务，也没有形成科学通过。 [新版全量回归](deep-research-evidence/research-d3-open-design-full-20261129.json) · [续验请求预检](deep-research-evidence/d3-original-bounded-continuation-preflight-20261129.json)

## 2026-11-27 外部全文解释复测

RetrievalAttention v2 从空任务经系统代理发现并下载 16 页指定版本全文，文件哈希匹配，来源缓存未命中。附录导航修复后，最终答复覆盖 CPU 索引检索、GPU 保留开头和最近窗口、两侧局部结果的重新缩放，以及等价性仅适用于选中集合。逐条核对第 4、5、6、14 页，正文 252 字符，落入隔离发布表。实际消耗为 13 次模型调用、54,695 Token，用时 92 秒。该已知案例的开发复测通过，首次独立验收结论维持原状，应用工作区的下游发布仍待验证。 [联网与内容复查](deep-research-evidence/h3-retrievalattention-cold-complete-20261127.json)

复用同一份真实生成的报告验证工作区交付。隔离 Java/Python 通过真实 HTTP 保存机器原稿和可编辑成果，重复投递未产生新成果。重启 Java 后，报告正文和两个成果版本均可找回。第 14 页引用可读取哈希一致的 v2 PDF，跨任务和无效来源访问返回 404。将 Java 保存的成果传入现用 React 组件后，引用按钮定位到第 14 页并保留任务、运行和版本身份。该流程未调用模型或写入生产工作区。 [工作区交付验收](deep-research-evidence/h3-external-workspace-handoff-20261127.json)

当前前端生产构建在 Chromium 的 1366×768 和 1024×700 视口验证了同一报告。引用弹窗显示附录原文，点击跳转后浏览器下载哈希一致的 16 页 PDF，第 14 页画布实际绘制并进入视口。关闭阅读器可返回报告，刷新后可重新打开同一报告。请求走隔离 Java/Python 的真实响应，任务快照一致，零工作区写入、零模型调用。 [Chromium 验收回执](deep-research-evidence/h3-external-report-chromium-20261127.json)

限制原句绑定和数字示例范围的组合版本完成 501 个模块、9,818 项全量离线回归，保留上一轮 9,817 个用例，零失败、零错误、零跳过。 [组合版本全量回归](deep-research-evidence/comparison-inline-limit-host-full-20261124.json)

## 2026-11-25 H1 首次独立执行

H1 仅使用冻结的论文 v1，单次提交，调用模型 9 次，消耗 41,516 Token，用时 205 秒。系统标为 `complete`，发布账本确认交付，工作区可见机器存档和可编辑版本。按第 5、6、9 页原文复核，回答写到了动态关键点、重建与噪声，遗漏初始共享知识、条件图像生成的关键环节和低信噪比下去噪后的残余偏差。人工验收未通过，独立通过数为 0。首次恢复检查发现验收任务如预期增加了报告，对这一项核对后完成原服务恢复，其他历史任务与旧运行保持一致。 [候选装载](deep-research-evidence/comparison-inline-limit-h1-candidate-load-20261124.json) · [首次执行与人工核对](deep-research-evidence/gsc-explanation-h1-first-real-20261124.json)

回查原始三次检索及七次读取，第 5 页初始化和第 9 页噪声实验均未进入检索结果。第 6 页解码器段落只在后续噪声问题的检索中出现，读取也只归给噪声义务。两轮取证判断把三个问题全部标为准备充分，最终审核也将三个问题及整答范围全部判为覆盖。复验时先用开发材料逐项核对目标段落能进入对应义务，再检查摘要式回答能否触发补读或显示证据缺口。此次审计仅覆盖历史返回结果，未重新检索或调用模型，历史独立验收不改判。 [检索和读取归属审计](deep-research-evidence/gsc-h1-source-routing-audit-20261125.json)

新版单论文解释在仅用任务材料、当前义务命中、同索引版本且尚无相关方法正文时，可用一个已有候选位置保留具备查询词重合的原文方法片段。保留首条命中、已绑定上下文和表格。用 LightGaussian 已保存的开发索引记录重放，三个候选位置保持不变，第 3 页方法片段替换摘要，首条原文及新片段身份不变。99 项相关检查通过。 [开发材料回放](deep-research-evidence/local-explanation-method-source-replay-20261125.json)

继续通过生产获取、读取和原文提取节点重放。方法段落只归属于初始化与压缩的解释问题，未归给同轮另一个标题问题。原文提取产生两段通过逐字核对的第 3 页证据，均出现在 15,513 字节的生成请求。请求在模型发送前截停。本次覆盖历史开发材料的取证到生成输入，未做新检索或报告生成，H1 独立验收未改判。 [读取归属及生成请求回放](deep-research-evidence/local-explanation-method-source-replay-20261125.json)

用当前的固定检查构造器重建 H1 计划，发现「接收端又如何重建场景」没有触发具体操作绑定。同一规则在开发对照中识别了「如何生成图像」与英文渲染提问，但漏掉了中英文重建及中文压缩问法。此处需要让取证准备度、写作和整答审核沿用同一套过程检查，并保留历史运行的原审核输入。此次只确定路由缺口，未改写旧审核或调用模型。 [过程检查路由回放](deep-research-evidence/gsc-h1-process-check-routing-20261125.json)

解释取证版本的全量离线回归在同步生命周期断言后通过，源码 `312de36d7` 对应 501 个模块、9,928 个检查，保留此前全部 9,926 个检查，测试期间源码保持一致。 [全量回归](deep-research-evidence/local-explanation-method-lifecycle-full-20261125.json)

新的过程检查词汇版本将重建、压缩与编解码的机制提问纳入原有过程绑定协议。取证判断、写作和整答采用同一版本。冻结的历史取证记录按原词汇读取，已结算请求不重发。用历史 H1 问题、相同已保存正文及模拟已覆盖响应重放，旧检查仍接受该响应。新版在缺少具体操作绑定时判为部分覆盖；开发夹具补齐对应输入、操作和输出后可通过。127 项相关测试通过。此次验证覆盖检查分流与绑定约束，未生成新答案或改判独立验收。 [过程检查路由回放](deep-research-evidence/gsc-h1-process-check-routing-20261125.json)

该修复的首次全量离线回归有 9,940 项通过、1 项失败。容量测试替身不能接收新的过程检查参数。替身更新为透传生产参数后，原有部分评估断言保持一致，93 项相关测试通过。源码 `537a81f9f` 完整复跑通过 501 个模块、9,941 项，保留此前全部 9,928 项。 [首次回归](deep-research-evidence/transformation-process-full-20261125.json) · [完整复跑](deep-research-evidence/transformation-process-capacity-full-20261125.json)

## 2026-11-25 H2 首次独立执行

H2 使用已冻结的 LoRA v1 和 DoRA v1，单次提交，调用模型 16 次，消耗 70,170 Token，用时 121 秒。十条候选均未通过事实核验，其中七条数值未与引用对齐、两条语义未确认、一条未能证明所述缺失。运行以 `inconclusive` 结束，工作区保存未完成说明，独立通过数为 0。恢复原服务后，核对了旧运行、其他任务及发布账本。 [候选装载](deep-research-evidence/comparison-benchmark-protocol-h2-candidate-load-20261125.json) · [首次执行](deep-research-evidence/adaptation-comparison-h2-first-real-20261125.json)

回查 H2 的保存输入，30 个来源和 71 个全文证据片段均无结构化表格单元格。DoRA 候选使用视觉语言实验的表格文本回答下游语言任务，表格未进入待审的单元格绑定。LoRA 两条候选所述倍数可在同版的其他已提取证据找到，但对应主张没有引用这些片段。部署候选的英文引文包含单次模型前向传播的上限表述，数值初审仍拒绝中文表达。开发题需分别验证任务范围、主张引用和计数表达，并保留现有的证据门槛。此次 H2 记录作为后续故障回放材料。

## 2026-11-25 H4 首次执行

固定的两版 LoRA 只提交一次。已取得来自两版的 32 段证据，其中结构化表格证据为零。五次模型调用成功，合计结算 22,116 Token。第六次调用在事实核验阶段结果未确认，保留 40,984 Token 的预留，276 秒后停在 `paused/unresolved_unknown`，未发布报告。以冻结 PDF 核对原主表行，v1 第 6 页与 v2 第 8 页的 WikiSQL、MNLI-m 和 SAMSum 有变动及保持项，均仅作评审核对数据。常规恢复发现既有 H4 工作区的预期变化，随后逐条核实唯一变化为该任务及新增暂停运行，原服务恢复后账本一致，未取消、续发或重复提交。H4 无科学通过，保留与 H2 共享 LoRA v1 的记录。 [候选装载](deep-research-evidence/comparison-h4-lora-versions-candidate-load-20261124.json) · [首次执行](deep-research-evidence/lora-h4-first-real-20261125.json)

只读复验确认 H4 现用库的运行载荷与 26 条调用账本逐项匹配原回执。核验调用仍无响应，预留 40,984 Token。已分配草稿版本 ID，工作区没有发布成果。历史八次检索共返回 17 个不同来源，读取 12 个，均无已核验表格。现有索引两版各有 13 条表格片段，未核验标记为真的分别有 10 条和 11 条，两版均无已核验列数据。隔离解析两份评审件能找到第 6 页和第 8 页主表，两张表均有合并表头、五列数据和斜杠分隔的组合指标，但产出零个已核验行。当前 PDF 列校验使用固定的表头词汇，覆盖范围主要是渲染评估指标。后续应先在开发材料上验证多行表头、参数量列及组合指标与 PDF 物理列的绑定，再验收新版本比较题。本次未改变现用索引、任务或请求。 [冻结账本与表格诊断](deep-research-evidence/lora-h4-frozen-call-and-table-routing-20261125.json)

正式解析链路加入两层基准表头核验。只有 PDF 绘制位置、唯一完整数据行、TEI 原文和相邻实体表注一致，才输出已核验列及行。用两份已用于诊断的 LoRA 文件回放，第 6 页表 1 保留 6 行，第 8 页表 4 保留 6 行、另 2 行仍未核验。参数量和组合指标均保留原文写法。错位数值、冲突表头及重复行身份的对照均被拒绝；未被实际引用的行不会进入证据。122 项定向检查通过。此次为解析和证据时保留原文的复验，未重建现用索引或改判 H4。 [两层表头开发回放](deep-research-evidence/two-tier-benchmark-columns-development-replay-20261125.json)

解析修复 `e4d9f52d2` 的 501 个模块、9,941 项研究回归全部通过。几何核验模块的专有测试已通过单独定向执行。已将该测试模块命名与研究套件一致，后续全量运行会自动收集。 [全量回归](deep-research-evidence/two-tier-benchmark-columns-full-20261125.json)

新研究运行按用户和当前检索义务均提到的精确数据集名称保留已核验表格，每版至多新增两条候选，优先让每个版本进入读取。用两版 LoRA 的隔离索引形态重建，沿用各五个候选位置，v1 读入一个表格片段，v2 读入两个，各有六条已核验行。45 项定向检查通过。原句即使已指明 SAMSum 与 R1/R2/RL，现有输出校验仍会拒绝表中原样的斜杠组合值，记录为下一个独立缺口。此次未重新创建现用索引或执行模型。 [基准表检索与读取回放](deep-research-evidence/named-benchmark-navigation-development-20261125.json)

具名基准表改动通过 503 个模块、9,959 项全量离线回归，保留此前全部 9,941 项，运行中源码保持一致。 [全量回归](deep-research-evidence/named-benchmark-navigation-full-20261125.json)

新研究运行可引用原表同一单元格内按顺序显示的组合指标。方法、数据组、完整指标名及数值必须在同一处显示并绑定到引用的已核验行。51 项定向测试通过。以 LoRA v1 第 6 页 SAMSum 的 R1/R2/RL 原表数值回放，结构校验通过，错误数据组被拒绝，缺少语义裁定时仍无法发布。回放使用模拟裁定，未执行真实模型。 [组合单元格回放](deep-research-evidence/bound-composite-table-cells-development-20261125.json)

组合指标初版的 504 模块全量回归中，9,975 项通过，一项在等待澄清状态时超过测试的五秒期限。保持该版源码及期限，单独复跑澄清与延后恢复的 35 项用例，全部通过。保留原全量失败记录。 [首次全量回归](deep-research-evidence/bound-composite-table-cells-full-20261125.json)

LoRA 两版均报告相同的全参数微调组合值。回放发现只更改正文版本标签时，旧校验仍可能通过。新运行以已核对的 PDF 首页版本标识绑定组合值，写错版本在独立语义核验前即被拒绝。两版正确陈述分别保留第 6、8 页引用。面向模型的写法提示只在已读取组合单元格的请求中启用。版本、表格、生成提示、澄清与延后恢复的 112 项定向测试通过。回放使用模拟语义裁定，没有真实生成。 [版本归属回放](deep-research-evidence/composite-table-revision-binding-development-20261125.json)

候选 `728309431` 完成 504 个模块、9,983 项全量离线回归。保留前次全部 9,976 项测试身份，先前超时的澄清测试亦通过，测试期限沿用原值。运行中源码和验证器哈希保持一致。另核对 D2-v50、Quest H3 和 KIVI H4 的提交预览，分别使用两份任务论文、零材料联网和两份任务论文，均沿用标准预算。DeepSeek 官方余额接口返回不可用，本次没有提交模型。 [新版全量回归](deep-research-evidence/composite-table-revision-binding-full-20261125.json)

## 2026-11-25 H5 首次执行

冻结的 LoRA v1、DoRA v1 只提交一次。6 次模型调用结算 33,568 Token，用时 97 秒，外部搜索为零。共享实验方案发回了完整的围栏内 JSON，在严格解析处拒绝，未发布报告。用原始回执复核，剥离单一外部围栏后仍有 24 项约束问题。共享准备预算被用于实验组步骤，固定状态更新及测量顺序、状态可用性和配对克隆均存在错误。新解析器接受单一完整 JSON 围栏，原始回复、严格 JSON、科学方案校验和独立审核仍保留。114 项定向回归通过。原服务恢复后核对了旧调用账本和 H4 暂停状态。H5 科学验收未通过，未重试。 [候选装载](deep-research-evidence/comparison-h5-dora-factorial-candidate-load-20261124.json) · [首次执行与约束复核](deep-research-evidence/dora-h5-first-real-20261125.json)

新增共享方案生成版本 2，显式规定共享准备、配对克隆、四组施加两因素两个水平、等预算训练及只读测量的顺序和引用方式。证据选择与实际发送共用这份指令。离线以 H5 保存的原输入重建，版本 1 请求身份完全相同，版本 2 保留 20 条证据和原模式约束，31,510 字节低于 32,000 字节上限。定向 118 项通过，非法预算引用仍无法送审。本次未生成新方案，版本 2 的真实产出和科学验收仍待验证。 [输入预检](deep-research-evidence/h5-shared-experiment-topology-preflight-20261125.json)

版本 2 的新 D3 开发题冻结为原始 3DGS v1 的克隆与分裂；材料哈希、75 段索引、仅任务材料和标准预算已核对。评审要求覆盖共同检查点、等优化步、数据隔离、亲子与优化器状态、峰值显存和双因素交互。此前 Compact3D 量化题及相同旧问题的未确认记录继续冻结。这条题用于开发验证，不计独立 H5。 [冻结定义](DEEP_RESEARCH_DENSIFICATION_FACTORIAL_DEVELOPMENT_20261125.json)

`009f74cc2` 的 501 模块、9,850 项全量回归通过，9,848 项基线全部保留。新 D3 用版本 2 真实执行一次，6 次调用结算 31,729 Token，95 秒。回复通过围栏解码，后续报告 25 项结构问题，包括状态来源、尚未创建的状态、干预操作绑定及测量状态不可用；没有预算引用或干预组合缺失错误。未进入科学审核、未发布方案，原服务和既有记录核对恢复。案例不同，不能据此判定 H5 的错误已修复。 [全量回归](deep-research-evidence/shared-experiment-topology-full-20261125.json) · [候选装载](deep-research-evidence/d3-densification-topology-candidate-load-20261125.json) · [首次执行](deep-research-evidence/d3-densification-topology-first-real-20261125.json)

共享方案生成版本 3 将干预操作固定在因素水平定义中，由服务器根据步骤的因素和水平解析。步骤生成的状态由唯一的创建步骤确定来源，待准备的输入和无创建步骤的状态会被拒绝。保存的原始回复和编译后的标准方案均保留，后者沿用科学审核与发布检查。D3 与 H5 的保存输入各保留 20 条证据，新请求分别为 29,607 和 31,772 字节，低于 32,000 字节上限。D3 仅替换重复操作定义后，原 25 项约束问题中有 4 项消失，旧稿仍因状态来源问题被拒绝。135 项定向检查通过，含一项使用模拟 HTTP 验证生成、独立审核、持久化及发布的贯通检查。本次回放没有新增真实模型调用，版本 3 的实际方案质量仍待验证。 [保存回执回放](deep-research-evidence/shared-experiment-references-replay-20261125.json)

版本 3 的 501 个模块、9,861 项离线回归全部通过，保留 9,851 个基线用例。随后以同一冻结 D3 开发题和原始 3DGS v1 论文单次复测，保持标准预算及仅任务材料，结算 7 次调用、34,339 Token，93 秒。四个干预步骤均按新协议选择因素水平，8 个状态有创建步骤。仍有 6 个状态无创建步骤，其中两项是训练开关，四项是显存或质量测量结果。诊断回放也检出原始资产被用于状态读取、只读测量步骤写状态等错误。方案未进入科学审核，未发布，原服务和任务账本已核对恢复。下一版需让原始资产、可变训练状态和指标观察在传输契约中分别拥有明确的引用位置，现有因果与发布校验继续约束方案。 [全量回归](deep-research-evidence/shared-experiment-references-full-20261125.json) · [候选装载](deep-research-evidence/d3-shared-references-candidate-load-20261125.json) · [单次实测](deep-research-evidence/d3-shared-references-real-20261125.json) · [回执诊断](deep-research-evidence/d3-shared-references-diagnostic-20261125.json)

新增共享方案生成版本 4。原始资产用步骤的 `inputIds` 引用，运行状态在创建步骤内声明并继承作用范围，指标通过 `measureOnSteps` 绑定只读测量步骤。编译后的方案保留资产引用，审核与发布仍使用独立科学检查及原有因果规则。163 项定向检查通过；模拟 HTTP 验证了审核、持久化、发布及报告中材料的展示。保存的 D3、H5 请求各保留 20 条证据，新版分别为 30,432 和 31,114 字节，低于既有 32,000 字节上限；原请求身份可精确重建。旧 D3 草稿和只转换字段但保留错误测量的草稿均被拒绝。本次没有新增真实模型调用。 [回放记录](deep-research-evidence/d3-owned-states-profile-replay-20261125.json)

版本 4 在 501 个模块的 9,871 项全量离线回归通过后装载。D3 第三次冻结开发执行单次提交，结算 3 次模型调用、6,965 Token，用时 16 秒，停在 `invalid_plan_response`，尚未调用版本 4 的共享方案生成。两个规划回复的四个叶子义务均多出一个空 `obligations` 数组。新增的初始规划兼容版本只用于共享方案版本 4 的新任务，仅移除这个空字段，保留原始回复并记录字段位置。分别回放两份真实响应，各自只使用该份响应即通过图上的原规划和材料校验，保留两项规划及六条规范化后的义务。非空子计划及其他不合规字段仍会被拒绝。131 项定向检查通过。原服务及账本已核对恢复，无方案发布或科学验收。 [全量回归](deep-research-evidence/shared-experiment-owned-states-full-20261125.json) · [候选装载](deep-research-evidence/d3-shared-owned-states-candidate-load-20261125.json) · [实测](deep-research-evidence/d3-shared-owned-states-real-20261125.json) · [原始规划重放](deep-research-evidence/d3-planner-leaf-normalization-replay-20261125.json)

规划修复与追问展示修复合并后，9,876 项离线回归通过，保留全部 9,871 个基线用例。随后 D3 第四次固定开发题单次提交，6 次模型调用结算 31,466 Token，用时 95 秒。初始计划首次通过并触发版本 4 的方案生成，请求 29,183 字节。模型在 6,144 输出 Token 上限返回 `finishReason=length`，25,719 字节的原始 JSON 截断在步骤数组，指标和分析尚未输出。本次草稿没有进入独立审核，原服务和历史账本已核对恢复。下一步需分别处理传输格式开销、输出上限与标准方案大小，仍限定在原整轮研究预算内。 [全量回归](deep-research-evidence/factorial-plan-leaves-followup-display-full-20261125.json) · [候选装载](deep-research-evidence/d3-shared-plan-leaves-candidate-load-20261125.json) · [实测](deep-research-evidence/d3-shared-plan-leaves-real-20261125.json) · [容量诊断](deep-research-evidence/d3-shared-plan-capacity-audit-20261125.json)

共享方案生成版本 5 保留版本 4 的资产、状态及指标结构，要求紧凑 JSON，并将单次输出上限设为 9,216 Token。原始传输上限为 48,000 字节，解析后的标准方案仍限 24,000 字节。追踪调用仍先从原整轮预算预留再按实际用量结算。用 D3 的真实保存输入重建，20 条原证据、材料范围和预算均相同，新输入 29,315 字节，低于 32,000 字节上限；按当前规则保守预留 39,555 Token。真实截断回复在解析前明确拒绝。134 项定向回归通过，涵盖带缩进的完整响应、传输超限、标准方案超限、已知失败不重发，以及模拟 HTTP 发送和结算。新版尚未提交真实内容验证。 [容量修复回放](deep-research-evidence/d3-shared-plan-capacity-replay-20261125.json)

版本 5 的首次全量回归在运行中遇到 D 盘可用字节归零，出现批量测试夹具创建错误，进程已结束。对受影响模块用系统临时目录执行，21 项通过。九轮已完成回归的历史夹具迁至 C 盘本机临时归档，约 1.40 GB；原 JUnit、日志、基线和运行数据库留在原位。跨盘重跑又复现 Windows 长路径问题，同一受影响测试用短路径通过。运行器现在可在指定卷创建独立短夹具目录，仓库内的结果证据和源码校验保持原有流程。两次中止记录均保留为环境诊断，版本 5 真实验证等待完整的全量结果。

短路径运行完整通过 9,883 项离线回归，保留 9,876 个基线用例。D3 第五次固定开发题单次提交，3 次模型调用结算 6,782 Token，用时 15 秒。原始计划与纠正回复均给四条义务附加 `purpose_note:null`，未调用版本 5 共享方案生成。版本 5 的新运行采用初始规划版本 3，只移除义务叶子上的冗余空值字段，并保留原始响应及字段位置。两份真实回复分别重放后，各保留两项规划及规范化后的六条义务，无需额外纠正调用；必要字段为空、附注非空或子义务非空仍被拒绝。195 项定向检查通过。原服务已核对恢复，版本 5 的真实方案生成及科学审核仍待执行。 [全量回归](deep-research-evidence/shared-experiment-transport-capacity-full-20261125.json) · [候选装载](deep-research-evidence/d3-shared-transport-capacity-candidate-load-20261125.json) · [真实执行](deep-research-evidence/d3-shared-transport-capacity-real-20261125.json) · [规划回放](deep-research-evidence/d3-planner-null-fields-replay-20261125.json)

初始规划版本 3 的 9,888 项全量离线回归通过，保留 9,883 个基线用例。D3 第六次固定开发题仅提交一次，结算 6 次模型调用、31,650 Token、111 秒。初始规划通过，版本 5 首次收到完整方案回复，输出 6,029 Token、23,913 字节，结束原因为 `stop`，本地模式校验通过。方案把场景图像、SfM 点云和共享检查点三个待准备资产声明为预先存在的状态，均被契约拒绝。尚未进入科学审核或发布，原服务和历史账本已核对恢复。后续需修正待准备资源与状态创建的归属，再验证完整科学方案。 [全量回归](deep-research-evidence/factorial-null-leaves-full-20261125.json) · [候选装载](deep-research-evidence/d3-shared-null-leaves-candidate-load-20261125.json) · [真实执行](deep-research-evidence/d3-shared-null-leaves-real-20261125.json)

## 2026-11-24 v46 真实比较

组合版本单次提交，14 次模型调用，78,530 Token，129 秒。跨论文可比性目标已绑定两篇论文，10 条已编译主张中有 5 条通过单项核验。数字示例未通过，初审记录了数值、表格绑定及示例范围问题。全答审核未通过，运行最终为 `inconclusive`，没有发布报告。原服务及历史记录已核对恢复。 [候选装载](deep-research-evidence/comparison-inline-limit-v46-candidate-load-20261124.json) · [真实执行](deep-research-evidence/baseline-comparison-v46-real-20261124.json)

v46 获得了带标记的基线表，但获取结果没有包含解释重训标记的同页原文。将 v45 实际读取的同版本第 6 页原文加入离线回放后，联合目标由零个可选配对变为 10 个，每个配对绑定同一数据组的 10 个单元格，引用原表与说明。新版在明确要求一组数字示例、且本机已检索到带标记表格时，从同页同版本的候选中保留至多一条说明，仍在原材料权限及读取上限内。577 项定向回归通过。实际获取与整题报告尚需复验。 [回放与回归记录](deep-research-evidence/comparison-benchmark-protocol-acquisition-replay-20261125.json)

用 v46 已授权材料的真实索引复验三条原查询。前两条原先在五个槽位中只留下表格和其他片段，第三条原已包含说明。调整后，前两条都能在五个槽位内带回第 6 页说明，全部原表身份保留。此项使用独立进程，核对了当前材料权限，未调模型或写入研究账本。 [真实索引核对](deep-research-evidence/comparison-benchmark-protocol-local-index-20261125.json)

`8eddf3738` 完成 501 个模块、9,822 项离线回归，保留原有 9,818 项，零失败、零错误、零跳过。同页说明替换普通检索片段的最终调整在其后另行核验。 [离线回归](deep-research-evidence/comparison-benchmark-protocol-loopback-full-20261125.json)

包含最终取证名额修复的 `717e2c51e` 通过 501 个模块、9,822 项全量离线回归，保留前一版本全部用例，零失败、零错误、零跳过。 [最新版离线回归](deep-research-evidence/comparison-benchmark-protocol-slot-full-20261125.json)

## 2026-11-25 v49 真实比较

候选装载核对了 `22365e7f5` 的源码及旧任务记录。单次真实执行消耗 17 次模型调用、79,924 Token、131 秒，外部搜索为零。带平台重训说明的同表数字示例通过单项核验，绑定两个方法的 10 个原表单元格。通过的其余三条主要是原始 3DGS 表示和训练。最终覆盖审核完成，三项部分满足、两项缺失，工作区机器版与最新版保存部分报告，原服务及历史记录已核对恢复。 [候选装载](deep-research-evidence/comparison-factual-review-v49-candidate-load-20261124.json) · [真实执行](deep-research-evidence/baseline-comparison-v49-real-20261125.json)

此次机制陈述引用了剪枝与蒸馏，但向量量化部分只引到另一种方法，核验未放行。跨论文边界草稿只保留有报告依据的 A6000 设置，后续审核仍因解释与原文绑定失败而拒绝。显存建议在此轮复测未通过，审核仍要求已有测量值，且建议被路由到了跨论文可比性义务。D2 维持 `inconclusive`。 [结果边界](deep-research-evidence/baseline-comparison-v49-real-20261125.json)

按 v49 首轮活动计划和实际检索账本重放，逐项复现 12 条历史读取顺序。LightGaussian 第 2 页包含剪枝、球谐蒸馏和向量量化的段落，当时已检索到但未读取。新版在当前机制义务下优先读取每篇论文的一段方法概述，保持原 12 个读取槽位，保留旧顺序已读的 4 个表格片段。将新增原文送入生产提取过程，重建的单论文生成请求在 24,000 字节上限内完整包含两段必要机制原文。177 项定向测试通过。该预检沿用历史核验材料，无新模型调用或报告发布。 [读取与生成请求回放](deep-research-evidence/d2-v49-mechanism-read-and-synthesis-preflight-20261125.json)

v49 的建议审核识别出了先测后选，仍因论文未提供既往峰值显存数据而拒绝。新比较运行对固定的部署检查建议使用专用审核问题，保留两篇原文及来源绑定，分别核对实际方法、同口径的测量步骤和依据未来结果作出的条件选择。以 v49 的原建议重建请求，审核输入由 7,407 字节降至 5,570 字节。旧拒绝结果仍被保留，带有错误引用的模拟通过结果仍被拒绝。202 项定向检查通过，真实建议与联合答复仍待验收。 [部署建议审核回放](deep-research-evidence/d2-v49-deployment-preflight-review-replay-20261125.json)

部署建议审核修复的 501 个模块、9,919 项全量离线回归通过，保留此前全部 9,912 项。v50 提交前预览确认沿用两篇冻结论文、仅任务材料和标准预算。服务商只读余额接口返回不可用，v50 尚未提交。 [全量回归](deep-research-evidence/comparison-deployment-preflight-full-20261125.json)

回查同一轮 FPS 边界审核，模型的结构化判断已识别引用不足，却在说明中引入速度数字，其中一处只出现在证据的节标题，模型绑定的正文引文并无该数字。仅回放诊断绑定时，原审核继续被拒绝。保留原判断及两条正文引用，改用聚焦测量条件和成对数据的模拟说明，诊断层通过。本次只确定诊断层失败原因，完整语义核验及真实报告仍待验证。 [FPS 边界诊断回放](deep-research-evidence/d2-v49-fps-boundary-diagnostic-replay-20261125.json)

新研究运行的证据边界审核版本 5 要求说明集中在决定结论的条件，并列出每条证据实际可引用的正文路径。来源校验只使用发给模型的字段。使用同一真实回执重新构造生产审核请求，旧响应在新旧流程均被拒绝。模拟响应沿用原命题、引用和判断，只简述可比性缺口，通过边界核验。回放预设了独立观察核验已通过，未调用模型，真实报告仍待验收。 [生产边界审核回放](deep-research-evidence/d2-v49-fps-boundary-diagnostic-replay-20261125.json)

保留审核版本断言的历史测试身份后，`2a2bdf37d` 的全量离线回归通过 501 个模块、9,926 项，覆盖之前全部 9,919 项，运行中源码保持一致。v50 提交预检继续使用标准预算和原两篇论文。DeepSeek 余额接口仍返回不可用，未提交真实生成。 [全量回归](deep-research-evidence/focused-scope-boundary-retained-full-20261125.json)

## 2026-11-25 v48 真实比较

`6eb82ccf0` 的 501 个模块、9,826 项离线测试通过，9,824 项基线用例全部保留。候选装载核对了源码指纹、PDF 解析依赖及既有任务、运行、调用记录。 [全量回归](deep-research-evidence/comparison-review-roles-full-20261125.json) · [候选装载](deep-research-evidence/comparison-review-roles-v48-candidate-load-20261124.json)

单次真实执行消耗 16 次模型调用、78,569 Token、140 秒，无外部搜索或全文获取。最终覆盖审核返回全部六项，但四项部分满足、两项缺失。先在同设置测峰值显存再选方案的建议获得核验。同页重训说明和 10 组候选仍进入生成，所选数字示例未通过核验。接受的四条主张主要覆盖原始 3DGS 与测试建议，LightGaussian 机制、对应数字及跨论文比较边界仍有实质缺口。后续可选修订所需 9,630 字节，高于允许的 6,757 字节。工作区机器版本与最新版本均读到部分报告，原服务及历史记录恢复并核对一致。D2 维持 `inconclusive`，无自动重试。 [真实执行](deep-research-evidence/baseline-comparison-v48-real-20261125.json)

用保存的真实审核回复回放数字示例。模型返回支持，同一表组的 10 个数值绑定了原表行号 9 和 10。诊断说明引用这两个行号时，新增数字检查将它们判为两个未绑定的测量数值。离线原型仅识别这条主张已绑定的表格行号，完全复现并消除了该项诊断错误。是否通过完整审核仍需验证。LightGaussian 机制一项另有独立问题，真实回复的说明为 17 段，超过解码上限 16 段。 [离线回放](deep-research-evidence/comparison-v48-diagnostic-replay-20261125.json)

实现后将相同的三条主张和保存的审核回复送入事实核验器。引用真实已绑定单元格的两个行号不再计作新测量。数字示例通过该批核验，存在未绑定数值的速度陈述仍被拒绝。167 项定向测试通过。没有再发模型请求，历史部分报告没有改写。完整跨论文边界、机制说明和最终覆盖仍需验收。 [实现回放](deep-research-evidence/comparison-v48-table-locator-replay-20261125.json)

继续用同一回执复现机制说明。放宽解码容纳范围后，「这一条件」中的「一」仍被当成新数量。解码保留所有说明段落和事实绑定，数字核验只把明确指代条件、陈述、断言或分句的「这一／那一」排除。真实机制审核批次回放通过，原表数字审核也保持通过。另将保存的跨论文边界草稿送入编译器，去除「未明确说明（仅提及……）」这一未知设置，保留已报告的 GPU、两篇引用及不可比边界。264 项定向测试通过。边界后续语义核验及整份报告尚未复测。 [机制与边界回放](deep-research-evidence/comparison-v48-mechanism-and-boundary-replay-20261125.json)

包含以上核验修复的 `22365e7f5` 通过 501 个模块、9,840 项全量离线测试。9,828 项基线用例全部保留，源码指纹一致。 [全量回归](deep-research-evidence/comparison-factual-review-resilience-full-20261125.json)

## 2026-11-25 v47 真实比较

单次执行，16 次模型调用，83,696 Token，141 秒。运行取得同页重训说明，联合目标提供 10 个候选配对，所选一组数字绑定原表 10 个单元格并通过单项核验。共六条主张通过。全答审核需要 12,830 字节，剩余额度允许的审核输入为 11,780 字节，审核在发出前停止。运行返回 `inconclusive`，工作区保存部分报告。原服务及历史记录已核对恢复，发布账本已确认交付。 [候选装载](deep-research-evidence/comparison-benchmark-protocol-v47-candidate-load-20261124.json) · [真实执行](deep-research-evidence/baseline-comparison-v47-real-20261125.json)

比较流程进入可选修订前，使用真实审核渲染器测算当前已核验答案与全部引用证据所需的最低额度，并从修订可用额度中预留。以 v47 第三批修订前的已结算账本作反事实回放，最低预留为 17,354 Token，下一批可选修订无法进入，模拟审核可在原 100,000 Token 上限内保留全部 6 项义务、原主张及 7 条引用证据。首轮与修订后的真实内容审核仍需验收。150 项定向回归通过，回放没有外部模型调用。 [预算回放](deep-research-evidence/comparison-v47-audit-reservation-replay-20261125.json)

以同一反事实预算执行一次隔离的真实全答审核，输入 14,555 字节，调用消耗 5,135 Token，完整返回六项审核义务，无结构错误。数字示例通过，仍留有额外处理成本、跨论文可比条件及有条件建议的缺口。此次仅审核已保存的回答，原研究运行及部分报告保持原记录，未取得整题验收。 [隔离真实审核](deep-research-evidence/comparison-v47-audit-reservation-real-20261125.json)

回查 v47 发出的两个相关分项核验。跨论文边界的首项观察引用了整个 `sourceContext` 对象，缺少具体的原文前文或后文字段，服务端据此拒绝该次返回，后续观察保持待核验。显存建议的核验将目标识别为先在相同设置下测量再选择，最终仍以论文无既往峰值显存数据为由拒绝。后续修复应分别验证字段级引用绑定与先测后选的适用条件，继续拒绝把模型存储占用当作峰值显存或未经测量指定胜者。

`ae328e4c5` 审核预算版本的 501 个模块、9,824 项离线回归通过，之前的 9,822 项全部保留。之后的分项修复在拟定比较边界时将「引用未说明」保留为证据边界，不把它当作原文报告的观察值。观察审核展示当前片段实际可用的字符串字段，显存建议按先测后选的条件核查。202 项定向测试通过。以 v47 已保存原文作两次隔离实测，一条硬件观察核验通过，部署建议以 `test_first` 通过，消耗 6,430 Token。完整跨论文边界与整题报告仍待验收。 [全量回归](deep-research-evidence/comparison-audit-reservation-full-20261125.json) · [分项实测](deep-research-evidence/comparison-v47-leaf-and-preflight-real-20261125.json)

## 2026-11-24 v45 真实比较

候选源码与通过 9,814 项回归的快照一致，装载前历史记录核对一致。v45 单次提交，调用模型 16 次，消耗 86,594 Token，用时 153 秒，外部检索为零。7 条主张通过单项核验，含由 10 个原表单元格支持的同口径数字示例。全答审核正常返回，但仅返回两项义务，义务身份检查未通过。原服务已恢复，历史数据核对一致。恢复后可从工作区读取该次运行的部分报告，发布队列已确认交付，同一报告版本在 Java 保存了机器存档和可编辑版本。运行快照中的 `published` 初始标记仍为 `false`。这次没有获得完整报告验收。 [候选装载](deep-research-evidence/comparison-cross-paper-boundary-candidate-load-20261124.json) · [真实运行](deep-research-evidence/baseline-comparison-v45-real-20261124.json)

该次计划把跨论文速度可比性与显存受限建议写成同一义务，旧路由只生成显存建议目标。新版同时检查用户原始问题和两个独立验收项，拆分速度边界和显存建议。使用 v45 保存计划离线重放后，新增的比较目标绑定两篇论文，原有目标与原始验收条件都保留。129 项定向回归通过，覆盖有和没有数字示例的提问。修复后的真实端到端输出仍待验收。 [混合目标重放](deep-research-evidence/comparison-v45-mixed-speed-advice-replay-20261124.json)

终审的旧请求按账本摘要精确复现，共要求七项义务，实际仅返回两项，且其中一项包含属于另一义务的检查编号。新版使用短编号和必填清单，服务端将编号映回原义务后再校验，漏报和串项仍拒绝。离线重放保留全部 16 条必引证据。隔离环境仅重放终审请求一次，实际使用 8,305 Token，返回全部七项。三项限制仍未提供必需的答复原句，终审继续无效，未产生新报告。此次只核验了终审是否逐项返回。 [终审短编号重放](deep-research-evidence/comparison-v45-audit-labels-replay-20261124.json)

拆分混合目标后的全量离线回归通过 9,816 项，保留上一轮 9,814 项。短编号终审变更通过 140 项定向离线测试，包含漏项、检查串项和截断响应，整套新源码另行验证。 [拆分目标全量回归](deep-research-evidence/comparison-mixed-speed-host-full-20261124.json)

终审进一步将限制原句与主张引用写在同一条绑定内。服务端把提交的原句还原到既有限制证据校验，错引或引用正文中没有的片段仍不能关闭限制检查。隔离真实复测返回全部七项，8,411 Token，全部义务均正常进入核验，无响应结构错误。终审仍发现原表数字示例的适用范围表述不够清楚，报告未发布。新版数字示例在正文中明确限于所列数据组和原表测量条件，离线重放保留十个真实单元格、全部来源和展示条件，并通过硬检查。两项变更共通过 276 项定向离线测试，组合后的整题真实验收待完成。 [原句绑定与数字范围重放](deep-research-evidence/comparison-v45-inline-limits-and-example-scope-20261124.json)

短编号终审版本的 501 个模块已通过 9,817 项全量离线回归，上一轮 9,816 个用例全部保留，零失败、零错误、零跳过。新组合版本在此基线上另行验证。 [短编号终审全量回归](deep-research-evidence/comparison-audit-labels-host-full-20261124.json)

## 2026-11-24 H3 首次独立执行

H3 从空材料、外部材料专用任务开始，候选运行前未命中本地缓存或历史正文。首次提交以 `external_discovery_unavailable` 结束。完成一次外部发现尝试，未发出全文获取请求。模型调用两次，消耗 2,506 Token，用时 11 秒，未发布报告。原服务和历史记录恢复并核对一致。本案例没有获得独立验收通过。 [候选装载](deep-research-evidence/h3-streaming-holdout-candidate-load-20261124.json) · [真实执行](deep-research-evidence/streaming-external-h3-first-real-20261124.json)

对开发样本测试了两条备用路径。通过同一隔离账本模拟 arXiv 元数据请求失败后，已知版本直接通过系统代理从 arXiv 取得 `2403.17888v3`，文件 SHA-256 与此前冻结下载一致，应用从第 1 至 3 页提取 9 个正文片段。账本包含一次元数据失败和一次全文获取成功，均无模型调用。另用公开标题关键词请求 DeepSeek Search，返回 `2312.12337v1` 候选。较早的编号查询曾只返回旧版本，另一次未给出可用候选。备用主题搜索只用于定位 arXiv 原文，正文由原 PDF 链路获取。两条路径均由独立开关控制，默认关闭。此次没有重新提交 H3，也没有做主题搜索到报告发布的真实端到端验收。 [冻结开发样本](deep-research-evidence/academic-fresh-development-parser-20261124.json)

2026-11-25，在独立进程用应用获取链路模拟 arXiv 元数据故障。以 LightGaussian 公开标题查询一次 DeepSeek Search，取得 `2311.17245v6` 和一个未指定版本的链接。探针选定 v6 后经应用的系统代理下载原 PDF，哈希与冻结样本一致，从第 1、2、10 页提取 7 个带位置的正文片段。临时账本记录元数据失败、备用发现成功、全文获取成功，未挂载共享数据，未调用语言模型。适配器随后过滤未指定版本的搜索结果，50 项定向回归通过。此次验证覆盖发现到正文取证，独立 H3 与有引用的报告发布仍待验证。 [隔离取证记录](deep-research-evidence/academic-topic-fallback-real-20261125.json)

新独立 H3 冻结为 SnapKV v1，题目检查观察窗口、池化及缓存保留内容。评审 PDF 从系统代理单独下载并核对版本、18 页和文件哈希。CLI 预览确认只传空材料任务、固定问题及原 `standard` 预算。 [冻结定义](DEEP_RESEARCH_SNAPKV_EXTERNAL_HOLDOUT_20261125.json)

SnapKV H3 首次且单次真实执行。持久化账本确认一次 arXiv 元数据精确发现和一次无缓存全文下载，两步均成功。实际解析 18 页，PDF 哈希与冻结件一致。11 次模型调用、39,566 Token、81 秒，机器版及最新版均读到 `partial` 报告。发布的一条主张解释了用观察窗口查询对前缀位置打分，所引片段在实际获取的第 7 页可逐字回查。草稿错误声称丢弃观察窗口 KV，核验拦下。已取得的证据包含第 7 页池化和拼接缓存的正文，未进入已通过的主张。通过了新鲜发现、全文获取和一条原文引用，完整科学解释未通过。原服务及历史记录已核对恢复，未重试。 [候选装载](deep-research-evidence/h3-snapkv-external-candidate-load-20261125.json) · [真实执行](deep-research-evidence/academic-snapkv-h3-first-real-20261125.json)

离线移除最后一轮取证判断记录，用当时的两个活动研究步骤及相同的 75 条候选重建请求。输入摘要及重放后的整条记录与真实执行一致。池化和缓存组成是两个独立检查项，每项收到六条候选，池中第 7 页对应的两段直接原文均未进入任一检查项。方法导航已经开启，但未把这两种问法识别为方法检查，均未按方法原文重排。取证选择与最终草稿的事实错误分别有记录，回放未调用模型或改变运行记录。 [末轮证据选择回放](deep-research-evidence/academic-snapkv-h3-readiness-replay-20261125.json)

扩展通用方法证据导航，识别询问步骤用途和最后保留内容的中英问法，并优先检查正文里的操作与保留关系。使用当时已结算账本和原候选池离线重建末轮请求，两个检查项均纳入各自的第 7 页原文，仍服从材料和输入预算。68 项定向回归通过，旧报告未改写。SnapKV 回执用作开发回放，后续独立验收需要新冻结题目。 [修复后取证选择回放](deep-research-evidence/academic-method-criterion-navigation-replay-20261125.json)

后续 H3 冻结为 PagedAttention v1，检查并行采样的提示 KV 共享及引用计数。评审文件单独下载，核对了版本、16 页和 SHA-256。CLI 预览确认空材料、`external_only` 和既有标准预算。 [冻结定义](DEEP_RESEARCH_PAGEDATTENTION_EXTERNAL_HOLDOUT_20261125.json)

包含方法证据选择和共享实验 JSON 解析修复的 `4acc68b39` 通过 501 个模块、9,848 项全量测试，保留全部 9,840 项基线用例。 [全量回归](deep-research-evidence/academic-method-experiment-wire-full-20261125.json)

PagedAttention H3 单次真实执行用时 149 秒，9 次模型调用、37,494 Token。精确 arXiv 发现及无缓存下载各一次，正文解析 16 页并核对冻结哈希。系统对两条陈述的事实核验通过，但它们都引用第 7 页的束搜索示例来回答并行采样，场景错配。最终覆盖响应无效，一致性检查冻结这两条陈述，机器版及最新版均保存无结论说明。原服务与历史记录核对恢复。科学内容未通过，未重试。 [候选装载](deep-research-evidence/h3-pagedattention-external-candidate-load-20261125.json) · [真实执行](deep-research-evidence/academic-pagedattention-h3-first-real-20261125.json)

对照取证判断、实际生成输入与草稿引用。两项检查先前各有 3 段和 2 段被取证判断选中，实际生成体仅收到其中 0 段和 1 段，两条草稿均未引用各自检查通过的片段。此处需要在取证与生成之间保留逐项证据归属，随后仍需独立核验来源事实和回答范围。未额外调用模型。 [范围归属复核](deep-research-evidence/academic-pagedattention-h3-scope-routing-20261125.json)

外部综述生成接入已核对的逐项取证包，按义务、检查项和指定来源优先保留原文及上下文，再放入可选证据，仍受生成输入预算约束。用保存的 PagedAttention 候选离线验证，原生成输入仅含四段不同取证原文中的一段，新选择器保留全部四段并形成两组证据包。78 项定向回归通过，未重跑模型，完整生成输入和成品范围仍需验证。PagedAttention 已用于诊断开发，不能用同一题计新的独立通过。 [证据包回放](deep-research-evidence/academic-pagedattention-h3-synthesis-bundles-replay-20261125.json)

从同一真实回执离线重建生产综合请求并在发送前截停。生成输入为 23,885 字节，四段必要取证均在模型请求中逐字出现，全部位于已获取的指定版本第 7 页。原报告与回执保持完整，成品范围仍须真实核验。 [完整请求预检](deep-research-evidence/academic-pagedattention-h3-full-packet-preflight-20261125.json)

下一独立 H3 冻结为 Quest v1，核对依当前查询估算页分数、选择读取范围与保留缓存三个要点。评审件经系统代理下载到独立目录，核对 11 页、文件哈希及第 2、4 页的方法锚点。原应用外部来源缓存未见此版本，历史研究载荷无此论文编号。提交驱动预检确认仅传提问、空材料、外部材料策略与标准预算。未创建应用任务，未提交模型，独立信用为零。 [冻结定义](DEEP_RESEARCH_QUEST_EXTERNAL_HOLDOUT_20261125.json)

## 2026-11-24 v44 真实比较

紧凑终审版本通过 9,793 项全量离线回归，保留全部 9,791 项基线用例。v44 仅提交一次，调用模型 17 次，消耗 86,518 Token，用时 179 秒，外部检索为零。两批修订返回，三个主张保持单项核验通过。紧凑终审真实发出并正常返回，输出为 959 Token。模型把一项适用范围判为已覆盖，却未提供规定的 `limitSpans` 原句绑定。服务端拒绝该审核响应，报告未发布。原服务已恢复，历史任务、运行和调用记录逐项一致。 [全量回归](deep-research-evidence/comparison-rendered-audit-packet-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-rendered-audit-packet-candidate-load-20261124.json) · [真实验收](deep-research-evidence/baseline-comparison-v44-real-20261124.json)

新版将必填证明字段放到固定检查项旁。复用 v44 三条已核验主张与全部六条必引证据，在隔离账本执行了 1 次终审，消耗 5,141 Token，正常结束。模型仍把已报告的参数当作未量化成本的说明，省略了原句绑定。离线重放保存响应时，服务端将这一项明确判为部分满足，保留可定位的缺口，终审维持无效并拦截发布。此次未重跑完整案例，离线重放没有新增付费调用。同一预算内总证据从 10 条降到 9 条，减少的是辅助上下文。 [终审复测和诊断重放](deep-research-evidence/comparison-v44-local-checks-audit-replay-20261124.json)

另定位到成对数字示例的事实核验漏绑。真实回复在范围审核里绑定了原表，并明确认可两行测量和表注，但在比较审核中只绑定了表注。新版仅在同一篇论文、同一版本、证据条件已由模型判定对齐且范围审核通过时，复用该条范围审核已经给出的原表引用。旧输入的请求摘要与真实账本一致。保存的同一回复离线重放后，该示例从未核验变为通过单项审核，10 个表格单元格绑定和同批另一条审核结果均保持一致。未新增模型调用，报告仍待完整核验。 [原表前提重放](deep-research-evidence/comparison-v44-row-premise-replay-20261124.json)

跨论文帧率比较的真实草稿引用了三段材料，但都来自同一篇论文，主体也写成了该论文表中的方法行。新版将明确要求跨论文比较速度的目标绑定到冻结的论文身份。边界陈述需引用各篇论文，硬件或分辨率等设置须逐条关联各自论文的证据。重放旧草稿时只隔离该比较项，使用两篇来源的测试草稿则可编译进入后续核验。该重放未调用模型或确认比较结论。 [跨论文边界重放](deep-research-evidence/comparison-v44-cross-paper-boundary-replay-20261124.json)

此前全量离线回归保留 9,793 项基线用例，实际 9,804 项通过、6 项失败。失败集中在外部检索的旧适配器，新版先判断备用功能是否启用，再读取其需要的字段。隔离副本回归的 175 项通过，包括这六项及新的跨论文范围检查。 [此前全量回归](deep-research-evidence/comparison-row-premise-host-full-20261124.json)

修复后 501 个模块的全量离线回归通过 9,814 项，上一轮 9,810 个用例全部保留，零失败、零错误、零跳过。此次使用了现有两篇论文的既定开发案例所需源码，真实比较仍单独记录。 [通过的全量回归](deep-research-evidence/cross-paper-boundary-host-full-20261124.json)

## 2026-11-24 v43 真实比较

阶段空响应处理通过 9,791 项全量离线回归，保留全部 9,788 项基线用例。v43 仅提交一次，调用模型 15 次、消耗 77,818 Token、耗时 154 秒，外部检索为零。三段生成均结束并编译 10 条候选主张，初始单项核验通过六条。提前终审已延后，两批修订均返回，事实复核新通过一条主张，该条来自第二批。最终审核仍未发出，其完整必需包为 24,255 字节，比当时剩余的 17,658 字节上限多 6,597 字节。原服务已恢复，任务、运行和调用记录逐项一致。报告未发布。 [全量回归](deep-research-evidence/comparison-stage-abstention-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-stage-abstention-candidate-load-20261124.json) · [真实验收](deep-research-evidence/baseline-comparison-v43-real-20261124.json)

用 v43 的已复核结果和实际预算重放终审，复现两次提示词准入失败。固定内容占 13,320 字节，其余部分包含 18 条必引证据。重放保留全部七条已核验主张，没有发出模型请求。后续需要在保留证据和审核义务的前提下验证终审预算。 [终审预算重放](deep-research-evidence/comparison-v43-final-audit-budget-replay-20261124.json)

终审输入版本 7 将模型审核内容聚焦于用户可见的已核验主张、条件、比较位置及其必引证据。访问级别复用原证据字段，相同审核绑定目录只传一次。表格与事实检查仍使用完整原始记录。对 v43 重放时，18 条必引证据的原文和上下文、全部审核项与已核验正文均保留。审核包缩减到 19,863 字节，隔离账本在同一 10 万 Token 上限内原子预留 22,182 Token，其中 1,295 Token 用于简短结构化审核响应。离线返回的空对象被拒绝，真实终审与发布仍待验证。 [紧凑终审与账本重放](deep-research-evidence/comparison-v43-rendered-audit-packet-replay-20261124.json)

## 2026-11-24 v42 真实比较

比较修订流程通过 9,788 项全量离线回归，保留全部 9,785 项基线用例。v42 仅提交一次，调用模型 7 次、消耗 27,037 Token、耗时 76 秒，外部检索为零。第一篇论文的生成调用正常结束，响应正文只有 JSON `null`。旧阶段解析要求 `answers` 对象，因此拒绝整段响应，并在发送第二篇或联合阶段前终止。此次未进入事实核验、修订或终审，报告未发布。原服务已恢复，任务、运行和调用记录逐项一致。 [全量回归](deep-research-evidence/comparison-facts-first-repair-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-facts-first-repair-candidate-load-20261124.json) · [真实验收](deep-research-evidence/baseline-comparison-v42-real-20261124.json)

新版将正常结束且正文为 JSON `null` 的响应记为该阶段全部目标未解决，原始响应与请求身份保留。v42 保存输入重放时，第一篇的四个目标未生成主张，第二篇和联合阶段可继续，未重发首个阶段。后续两步使用空的离线测试响应。集成测试另覆盖后续阶段返回候选主张、首篇缺口保留、独立事实核验和完整发布门槛。截断、身份错误和结果未确认仍按既有校验流程处理。 [阶段空响应重放](deep-research-evidence/comparison-v42-stage-abstention-replay-20261124.json)

## 2026-11-24 v41 真实比较

合并帧率范围与数量级区间修复后的全量验收通过 9,785 项，保留全部 9,774 项基线用例。v41 仅提交一次，在仅任务材料范围内调用模型 15 次，消耗 83,325 Token，耗时 229 秒。帧率范围检查在真实运行中拒绝一条越界主张。全答终审成功返回，其中三项部分覆盖、两项缺失，两个通过单项核验的表述仍有适用范围歧义。前两批修订取得响应，第三批的必需证据包为 13,143 字节，超出当时剩余的 11,555 字节额度，未发送。最终两条主张保持单项已核验，报告未发布。原服务已恢复，任务、运行和调用记录逐项一致。 [全量回归](deep-research-evidence/comparison-range-and-rate-verified-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-range-and-rate-candidate-load-20261124.json) · [真实验收](deep-research-evidence/baseline-comparison-v41-real-20261124.json)

旧版将含普通条件建议的报告排除在先修订后终审的流程之外。新版在比较单元齐全且存在可修复硬核验错误时，允许普通建议与事实共用该顺序。冻结输入重放确认首个后续请求由终审改为修订。按历史调用账本扣除 7,882 Token 的提前终审消耗后，原先被拒的第三批可在 19,437 字节的提示词预算内形成 19,367 字节的待发送请求。这是容量重放，真实修订、语义核验和最终发布仍待验证。修订指令同时继承指定数值示例的范围，并要求保留有依据的观察及条件，避免把引文未覆盖的数值表述为整篇论文未报告。 [修订顺序与容量重放](deep-research-evidence/comparison-v41-repair-flow-replay-20261124.json)

## 2026-11-24 v40 真实比较

审核包版本 6 通过 9,774 项全量离线回归，保留全部 9,773 项基线用例。候选服务通过源码哈希、PDF 解析依赖和历史记录一致性检查。v40 仅提交一次，调用模型 17 次、消耗 83,129 Token、耗时 207 秒，外部检索为零。全答终审已成功发出并返回七项判定，五项仅部分覆盖。终审发现 FPS 的适用范围有歧义，第二批修订触及普通 Token 预算。单项核验保留六条结果，本次未发布报告。原服务已恢复，任务、运行和调用记录与切回前逐项一致。 [全量回归](deep-research-evidence/comparison-bounded-audit-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-bounded-audit-candidate-load-20261124.json) · [真实验收](deep-research-evidence/baseline-comparison-v40-real-20261124.json)

新版在仅允许一个数值示例的比较中，将带明确单位的帧率数值和范围约束到指定的对照项。两栏可报告带场景或设置的定性结果，并保留必要的处理成本和方法参数。用 v40 原始记录重放时，两条越界帧率主张进入修订，其余九条候选主张及引用逐项一致。三个生成阶段保留全部必需证据且均在 24,000 字节内。历史版本的生成输入逐项一致。此重放未调用模型，仍需复验两栏定性内容、证据覆盖和终审结果。 [帧率范围重放](deep-research-evidence/comparison-v40-frame-rate-scope-replay-20261124.json)

数值核验版本 17 识别共用数量级的区间写法。v40 的 `1–5百万` 与原文 `1-5 million` 均解析为一百万至五百万，仅恢复该条候选的语义复核资格。将上界改为六百万仍会被拒绝，其余三条数值拒绝逐项保留。原引文与历史记录保持原样。 [区间核验重放](deep-research-evidence/comparison-v40-shared-range-replay-20261124.json)

## 2026-11-24 v39 真实比较

比较版本 16 全量离线回归 9,773 项通过，原有用例全部保留。固定案例 v39 提交一次，16 次模型调用、85,028 Token、168 秒，未进行外部搜索。三个阶段共编译 11 条草稿，数字示例和可比条件均通过结构与硬检查，语义判定尚未通过。4 条其他主张通过单项核验。全答审核在发送前因载荷大小被拒绝，最终无已核验报告发布。原服务和既有记录已核对。 [全量回归](deep-research-evidence/comparison-scoped-verification-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-scoped-verification-candidate-load-20261124.json) · [真实验收](deep-research-evidence/baseline-comparison-v39-real-20261124.json)

审核包版本 6 精简重复的审核说明、目标目录和版面元数据。用 v39 终审前的调用账本和答案复现旧版超限，旧版需 22,955 字节，上限 21,320 字节。新版在同一上限内生成 21,318 字节的完整包，全部 13 条必引证据逐字段一致，报告检查项、主张和发布校验不变。此次仅在本地截获待发包，未取得真实终审判定。 [预算准入重放](deep-research-evidence/comparison-v39-bounded-audit-replay-20261124.json)

## 2026-11-24 v38 真实比较

版本 15 全量离线回归 9,773 项通过，原有 9,771 项全部保留。v38 固定案例提交一次，14 次模型调用、80,686 Token、151 秒，未搜网页。三阶段编译 11 条草稿，没有结构错误。模型从系统提供的选项中选中同一数据组的第 9、10 行，绑定 10 个单元格；可比条件也成功编译。4 条单独核验通过，修订未新增通过项，全答审核暂扣已通过主张，最终没有发布已核验结论。原服务已恢复，任务、运行和调用记录核对一致。 [全量回归](deep-research-evidence/comparison-matched-pair-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-matched-pair-candidate-load-20261124.json) · [真实验收与硬检查重放](deep-research-evidence/baseline-comparison-v38-real-20261124.json)

数值检查把系统示例导语中的“两种”当作原文数值。用保存的实际主张只调整该处导语，原有 10 个绑定及引用保留，示例通过确定性硬检查；改动任一表格绑定值仍被拒绝。可比条件虽然结构有效，但在观察设置里跨数据组再列 FPS，触发缺少表格绑定。全答审核仍把分别归属两篇来源的处理描述判为冲突。完整报告需要继续修复这两个链路，并进行真实语义核验。

版本 16 改用不含计数的原表导语，联合阶段把设备、数据组和分辨率等设置与原表结果分开，并要求全答审核在同一对象和范围内指出具体矛盾。生产路径离线重放保留 v38 所选的 10 个单元格和引用，示例通过硬检查，改值仍被拒绝。旧稿中重复的 FPS 被单独拒绝，模拟的范围说明可编译。审核输入的已核验文本和版面均未改变，新的全答判断尚未真实运行。 [生产路径重放](deep-research-evidence/comparison-v38-scoped-verification-replay-20261124.json)

## 2026-11-24 v37 真实比较

版本 14 全量离线回归 9,771 项通过，原有 9,770 项全部保留。v37 固定案例提交一次，14 次模型调用、75,341 Token、163 秒，未搜网页。三个草稿阶段均通过输入检查并返回可解析结果，共编译 9 条草稿，其中 4 条通过单项核验。修订未新增通过项。全答审核发现来源表述存在歧义，暂扣 4 条已通过的主张，最终结果无用户可见的已核验结论。原服务已恢复，现有记录核对一致。 [全量回归](deep-research-evidence/comparison-joint-catalog-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-joint-catalog-candidate-load-20261124.json) · [真实验收](deep-research-evidence/baseline-comparison-v37-real-20261124.json)

数字示例获得专用输出。模型在同一张表上选了标记基线一行中的两个数据组，缺少既有方法与压缩方法的成对行，校验拒绝了示例。可比条件在单个设置内多写了证据引用字段，违反该结构的现有契约；另有 5 条单论文内容在数值核对或单元格绑定处被拒绝。下一阶段需从已绑定的表格建立可选择的成对数据组选项，验证可比条件的引用关联，并让全答核验使用论文列的正式归属。完整比较仍待验证。

版本 15 已实现成对表格选项。带匹配表注的原表由系统提供行对和数据组，模型选带身份的选项后，系统展开精确单元格及表注引用。离线重放 v37 时，新版复用全部必需证据，在 23,996 字节的联合输入中编译原表第 9、10 行。可比条件只接受已在主张引用集合中声明的设置引用。全答审核为 3 条有明确论文列归属的主张附上展示标题，措辞和布局不变。原响应保留，未新增模型调用或通过科学验收。 [成对示例与边界重放](deep-research-evidence/comparison-v37-pair-boundary-replay-20261124.json)

## 2026-11-24 v36 真实比较

版本 13 的全量离线回归通过，9,770 项且保留原有 9,769 项。候选已核对源码、PDF 解析和既有记录。v36 固定案例提交一次，7 次模型调用、21,691 Token、159 秒，外部搜索为零。联合阶段的必需证据未能装入输入窗口，综合请求未发送，报告未发布。原服务已恢复，任务、运行和调用记录核对一致。 [全量回归](deep-research-evidence/comparison-example-boundary-host-full-20261124.json) · [候选装载](deep-research-evidence/comparison-example-boundary-candidate-load-20261124.json) · [真实执行及重放](deep-research-evidence/baseline-comparison-v36-real-20261124.json)

对保存输入重放，联合阶段 16 组必需证据占 25,773 字节，窗口为 24,000 字节。内存原型只压缩联合阶段的目标目录，保留两个单论文阶段及共 44 组必需证据，三个阶段都能通过输入准入，未调用模型。v36 的数字示例被计划写成两条都指向同一组数字的标准，仍需合并为一个专用输出目标，并保留终审对两条标准的逐一核验。

版本 14 已实现独立联合目标目录、精简说明和同一数字示例的标准归组。生产路径离线重放时，版本 13 仍复现原超限，版本 14 保留全部 44 组必需证据，联合阶段载荷为 23,965 字节。两条示例标准仍在计划中，均指向一个专用输出，匹配行和表注可用。进入综合时剩余 11 次调用，等于预估最低调用数，真实生成和终审尚待复验。 [新版代码重放](deep-research-evidence/comparison-joint-catalog-v36-replay-20261124.json)

用 v36 保存的实际表格和表注构造固定响应，经新版综合节点成功编译同一数据组的两行 FPS 和体积数据。四个单元格精确绑定，去掉表注后，该示例被拒绝。此项是离线编译验证，未提交模型请求，也未核验完整报告。 [表格示例编译](deep-research-evidence/comparison-joint-catalog-example-compile-20261124.json)

## 2026-11-24 v35 真实比较

仅依据任务中的两篇论文提交固定案例一次。共 9 次模型调用、44,057 Token、196 秒。两篇单论文草稿均通过结构编译，联合阶段收到的原始 JSON 缺少闭合括号，校验拒绝该响应，未进入终审，也未发布结论。原服务已恢复，任务、运行和调用记录核对一致。

计划保留了「只选一组数字示例」的原话，但英文标准 `baseline comparison example` 未被识别为专用数字示例。需要分别追踪同口径数字示例和证据允许的可比条件。 [候选装载证据](deep-research-evidence/comparison-structured-example-candidate-load-20261124.json) · [真实执行证据](deep-research-evidence/baseline-comparison-v35-real-20261124.json)

版本 13 的离线重放精确复现了旧版输入，并将新版联合阶段拆出数字示例、可比条件两个目标。必需证据保留，一条可选证据因载荷调整退出。用实际表格及表注编译了两条模拟响应。最低调用数仍为 11 次，案例进入合成时有 12 次额度。新版还需真实生成、独立核验与完整发布。 [输入重放记录](deep-research-evidence/comparison-example-boundary-v35-replay-20261124.json)

提交前检查已核对 v36 和 H1–H5 冻结定义、材料大小及 SHA-256。v36 保持仅用任务中的两篇论文，H3 保持空任务材料且只从联网获取，供验收者核对的 PDF 留在应用之外。通过本地接口确认既有 35 次 D2 尝试全部已有明确终态，现用研究服务健康检查通过。此次检查没有新增提交。 [只读准备记录](deep-research-evidence/comparison-v36-holdout-readiness-20261124.json)

## 2026-11-24 v29 真实比较

DeepSeek 账户恢复可用。正常恢复 Docker、既有 Java 和原 Python 服务，RAG 与 GROBID 健康检查均通过。候选装载后核对后端源码、旧任务、运行及账本，确认 PDF 依赖可导入。提交固定案例 v29 一次，8 次模型调用均已结算，共 43,140 Token、255 秒，未联网搜论文。终态为 `failed/invalid_comparison_stage_response`，无新报告。原服务已恢复，当前任务、运行和调用记录核对一致。 [装载证据](deep-research-evidence/comparison-example-repair-candidate-load-20261120.json) · [真实执行证据](deep-research-evidence/baseline-comparison-v29-real-20261120.json)

拒绝发生在第三个比较写作阶段。两篇论文的各自阶段均保存了通过结构检查的回复。综合阶段返回完整 JSON，前两个目标 ID 合法，数字示例的 ID 被模型写成 `joint_ob-2-2_matched_example`，与冻结的 `joint_requested_numeric_example_matched_example` 不符。该正确 ID 在实际请求的目标行中被压缩为 `{"$":10}`，明文只出现在共享字符串表。当前保护拒绝了第三阶段，未进入科学审核。下一处修复应让输出必须逐字复制的目标 ID 保持明文，同时用保存请求校验容量、权限与历史请求身份。原回复不改判、不重发。

实体 PDF 定位在实际研究中已运行。两批共 36 条取证，15 条精确定位、21 条未定位，无 PDF 解析进程失败。由于未发布新报告，本次不能验证最终报告页码保存。v29 提交前的历史准备记录如下。

## 真实报告读取与 PDF 引用定位

v27 的实际部分报告可打开、查看表格、展开所保存的原文摘录，并在刷新后重新打开。只读浏览器验证前后任务快照一致。已保存报告中的 10 条引用均无页码。现用容器对两篇已核对哈希的 PDF 均复现 `ModuleNotFoundError: pypdf`，已有依赖清单包含该依赖。以隔离镜像补齐后，两篇分别解析出 14、19 页，原定位规则精确定位 3 条引用。v29 本地候选装载脚本已加解析依赖检查。[浏览器与解析证据](deep-research-evidence/v27-browser-pdf-readonly-20261120.json)

新版定位统一 PDF 与索引间可核实的排版差异，例如 FPS 两侧空格、图号空格、项目符号和少数希腊符号的断词。全段引文须在归一化后匹配且只在一个物理页命中；改数、改不等号、跨两个页出现的同一片段均不能出具唯一页码。断网隔离镜像在同一组文件上定位 8 条，剩余 2 条分别涉及公式和表格文本顺序。72 项相关回归已通过，历史定位和旧报告保持保存状态。

后端 `98c0bb1d3` 全量离线回归 9,760 项通过，原 9,759 项全部保留，无失败、错误或跳过。运行前后验证器与源码哈希一致，并复核了 1,144 个源码文件和三份本地运行产物的哈希。真实 v29 仍无请求意图或提交收据。DeepSeek 余额接口返回不可用（−0.02 元），本次只读查询未调用模型。[全量离线验证](deep-research-evidence/citation-pdf-typography-host-full-20261120.json)

用该后端源码和补齐 PDF 依赖的镜像做断网冷启动，独立 SQLite 包含 v27 与 D3-v7 的保存副本。ASGI 启动及研究能力、状态读取接口通过，两条运行及 86 条调用记录前后一致。v27 仍为部分成果，D3-v7 仍待确认且服务端只允许停止。验证跳过向量预热与定时监控，不连接现用数据，也没有切换服务。DeepSeek 余额复查仍为不可用，v29 未提交。 [候选冷启动证据](deep-research-evidence/v29-candidate-cold-start-20261120.json)

进一步从现用研究库以 SQLite 只读连接导出一致快照，在同一断网候选中启动。快照包含 425 条运行、11,173 条调用、463 条操作回执、283 条发布和 283 条待投递记录。启动和只读查询前后，五张表的逐行哈希一致，SQLite `quick_check` 通过。快照含 17 条暂停运行，采集时无排队、运行中或停止中的任务。检查沿用上文对向量预热与定时监控的隔离，原服务持续运行。 [完整研究库副本证据](deep-research-evidence/v29-full-research-copy-20261120.json)

检查本地 v29 装载脚本后，补上提交研究前的失败回退。原服务尚在运行时直接报告装载错误。若已停原服务，则按容器 ID 停止本次候选、恢复原服务，并重新核对健康状态和切换前记录快照。若核对失败，明确报告恢复未获验证。用模拟 Docker 命令检查六种路径，覆盖成功、切换前失败、候选未启动、启动后核验失败、数据核对不匹配和已有同名候选。没有对现用 Docker 执行切换。官方余额复查仍为不可用（−0.02 元），本地无 v29 提交意图或收据。

用实际 v27 报告和原 PDF 做浏览器验证。报告引用按证据 ID、PDF ID 和引文哈希匹配后，只在隔离浏览器响应中加上离线核实的页码，工作区列表和研究状态接口使用同一份验证快照。点击「跳到引用页」后，阅读器稳定显示原始 3DGS 第 4 页并显示页级定位提示，可返回成果并在刷新后重新打开。工作区快照前后哈希相同，零写入、零模型调用。页码未定位或不唯一时，入口显示「打开论文」。本次证实阅读器能使用已核实的页码，v29 新报告的页码持久化与完整报告验收仍需真实运行。

Java 侧用模拟的 Python 完成响应通过生产 HTTP 入口发布并从内存数据库重新读取。重复读取研究状态只保存一份机器原稿和一份最新成果。两个成果均保留同一论文的第 4 页和第 7 页两处引文，未定位的第三处引文仍无页码。研究控制器及只读投影共 53 项测试通过。

将实际 v27 工作区以只读方式复制到独立 Java/H2 服务，验证浏览器编辑和保存。单次保存返回 HTTP 200。从全新浏览器的成果列表可打开修改稿、展开原有引用，并从「版本」查看没有改动的研究原稿。来源、引文、运行及报告版本的绑定保持一致，修改前正文仍在历史中。重启隔离 Java 后读回的工作区与重启前完全相同，原服务工作区始终一致。此项覆盖已有报告的编辑和找回，未执行真实追问或新生成。 [浏览器与隔离持久化证据](deep-research-evidence/v27-report-edit-persistence-20261120.json)

在实际 v27 报告的副本上，由浏览器提交一次「补查缺口」。隔离 Java 先绑定子运行，再发出激活请求。隔离 Python 用生产创建逻辑冻结原有两篇论文的文件哈希和检索范围，继承 26 条来源片段及 48 条证据。原报告版本按内容哈希作为待核实背景保存，继承的证据仍须按新问题审核。测试在激活处截断，新运行留在队列，未启动图或模型。隔离父运行和原工作区均保持一致。 [补查入口及材料继承证据](deep-research-evidence/v27-report-followup-isolated-20261120.json)

用同一 v27 报告补验跨论文阅读。在 1366×768 和 1024×700 下，从原始 3DGS 阅读焦点点击一条已精确定位的 LightGaussian 引文，均跳到 LightGaussian 第 6 页并显示定位提示，可返回同一报告并在刷新后恢复。窄屏下已打开的成果会自动恢复。页码和一次切换阅读焦点的保存只在隔离浏览器响应中模拟，两次检查前后实际工作区哈希一致，无服务器写入或模型请求。另用已核对哈希的两篇原 PDF 检查余下两条未定位引文。原始 3DGS 第 4 页含式 (4)–(6)，但平面抽取未保留上下标结构。LightGaussian 第 6 页含表 1 的目标行，但平面抽取将 LPIPS 列末尾和下一数据集的 FPS 拼接。两处为诊断候选页，仍保留未定位状态。浏览器跳转使用另一条已独立核实的引文。

## 保留用户明确要求的数字示例

第 16 版在锁定研究计划前核对用户是否明确只要一组数字示例。模型漏掉该联合义务时，补入用户原文锚点和原有联合来源范围，并进入正常检索和证据审核。独立数字示例和显存建议采用各自的结构校验。回放 v25 的保存计划与已获取证据，联合阶段恢复三个目标，原 8 条必需证据全部保留，请求为 23965 字节。109 项针对性回归通过，尚未用新规则提交整链路真实比较。

## 联合写作的评估条件取证

v28 候选源码全量回归通过 9749 项，旧 9746 项全部保留，容器装载的源码哈希及既有记录核对一致。真实任务提交一次，首次 `resolve_brief` 失败，终态为 `failed / provider_payment_rejected`，没有已结算模型回复及报告。账本计入 4632 个预算单位，账本未收到提供方用量。用原服务配置只读查询官方账户接口确认账户暂不可用，未重试该任务。原服务与全部现有记录已核对恢复。[全量回归](deep-research-evidence/comparison-protocol-priority-host-full-20261120.json) · [候选装载](deep-research-evidence/comparison-protocol-priority-candidate-load-20261120.json) · [v28 回执摘要](deep-research-evidence/baseline-comparison-v28-real-20261120.json)

v27 原始联合请求缺 LightGaussian 自身评估条件，重训基线说明仍在。新建比较运行在有独立速度比较目标时，优先给每个有关来源保留一条正文评估条件候选。必要证据仍先满足，候选仍受 20 条和 24,000 字节限制，来源权限及原文核验沿用原流程。用 v27 保存的阶段输入和必要证据回放，两个平台语境均处于各自可引用的原文，联合请求为 23,993 字节，8 条必需证据及数字示例的表格单元保留。129 项针对性回归通过，真实生成和最终报告仍待复验。

## v27 同表实例发布与剩余缺口

分辨率预热的数字预检已修复。保存的 v27 草稿与原始 3DGS 原文回放，旧契约将英文倍率和两处上采样检查点误判为缺数，新契约允许原草稿进入语义审核。错误倍率、错误迭代点、把重复频次当倍率以及原文未报告上采样次数仍被预检拒绝。原引文和草稿保持原文，最终是否支持该表述仍由语义审核决定。

分辨率修复后的首轮全量回归为 9753 项通过、1 项失败，旧 9749 个测试身份全部保留。失败用例仍将已启用的版本 16 当作未知版本，现改用未声明的版本 17 保持原检查目标。该次全量仍记录为失败。[全量回执](deep-research-evidence/comparison-resolution-schedule-host-full-20261120.json)

单组数字约束复查：v27 两个分栏请求都明确提示整份报告只有一组联合数字示例，但每个 LightGaussian 分栏目标仍可引用 80 个表格单元格，每个原始 3DGS 分栏目标仍可引用 90 个。原始生成回复中，LightGaussian 的存储画质和渲染速度两栏实际选择了 8 个和 2 个单元格，联合示例另选 10 个。下一处修复应约束结果数字的输出归属，同时保留分栏用于作定性阐释的原表证据和必要的方法或处理成本数值。

新建比较任务中，请求明确只要一组且计划有唯一配对示例时，写作校验只允许该配对示例输出已识别的基准指标单元格。其他分栏仍可看到和引用原表做定性说明，训练等处理成本的单元格仍可用。按保存的 v27 请求和回复回放，两条额外数字草稿被隔离，联合示例十个单元格及八条必要证据仍可用。232 项相关测试通过。尚需真实生成验证分栏能否改成完整的定性说明。

该写作校验版本全量通过 9755 项，旧 9754 项全部保留，包括上轮误将版本 16 当未知版本的测试。[全量回归](deep-research-evidence/comparison-example-output-host-full-20261120.json)

新版在编译草稿时保存配对示例的声明身份，修订复核和最终发布都检查基准单元格的归属。示例有表格绑定时，仍须保留同一张表、同一数据组、两行同名指标。重放 v27 已发布的五条结论，额外表格数字被拒，原配对示例保留。无表格绑定的原文数字仍由原有引文和语义审核处理。

修复候选全量离线 9746 项通过，旧 9734 项全部保留。以相同两篇和固定问题真实提交一次，16 次调用全部结算，79,248 Token、180 秒。报告发布了一组包含双方存储、画质和 FPS 的同表重训对照；仍为 `partial`，未通过科学验收。原服务、任务、运行及调用记录均核对恢复。[全量回归](deep-research-evidence/comparison-bounded-review-host-full-20261120.json) · [候选装载](deep-research-evidence/comparison-bounded-review-candidate-load-20261120.json) · [运行记录](deep-research-evidence/baseline-comparison-v27-real-20261120.json)

联合 FPS 结论的设置子项现在进入本篇事实审核。审核指出所引 A6000 段落证明的是重训基线的硬件，不能证明 LightGaussian 自身的运行平台；实际证据集中另有 LightGaussian 评估设备的原文，这条结论没有引用它。先测显存再选择的建议被审核器当作正式实验，要求已有实测值。发布表格另列了 LightGaussian 的两组数字，未满足只选一组的呈现约束。机制和处理成本也有未核验项，且修订在复核前因预算停止。

## v26 比较终态与审核协议

第 16 版全量离线回归通过 9,734 项。独立候选只提交一次，17 次模型调用全部结算，共 83,978 Token、188 秒。原服务已恢复，既有任务、运行与调用记录逐项一致。数字示例进入计划和草稿，报告发布 6 条分栏事实，整轮仍为 `partial`，科学验收未通过。[全量回归](deep-research-evidence/comparison-preserved-example-host-full-20261120.json) · [候选装载](deep-research-evidence/comparison-preserved-example-candidate-load-20261120.json) · [运行记录](deep-research-evidence/baseline-comparison-v26-real-20261120.json)

三条联合草稿均未通过复核。跨论文 FPS 判断缺经审核的比较前提，A6000 重训基线数字示例被当作设置对齐未知，显存建议已经写明先实测再选择，但仍被同一标准拒绝。发布正文只呈现 LightGaussian 的两组表格数值和原始 3DGS 的实时帧率陈述，缺少要求的唯一成对示例、可比性说明和显存建议。

覆盖审核另有独立的传输故障。初次审核把 LightGaussian 答案正文当作请求锚点，定向纠偏正确指出原始 3DGS 的流程缺项，却因返回行数组被全量比较审核对象协议拒收。新建比较运行分开选择整份审核和定向纠偏的传输格式，旧运行继续使用原有协议。纠偏回复仍须通过逐目标校验和证据校验。

复查保存的 v26 回复确认，显存审核将 `test_first` 误放在 verdict 根级，同表审核在条件差异中重复了同一条 A6000 引用。离线回放中，前者按原决策移入建议审核后通过，后者仅移除值和引用完全相同且可绑定自身原文的重复项后通过比较审核。两项回放分别覆盖建议审核和比较条件审核。跨论文设置子项作为单条事实核查，比较所需数据和条件继续独立对全部引用做蕴含检查。最终报告仍需用真实案例确认。

## v25 完整比较与规划缺口

第 15 版按原预算提交一次，16 次模型调用全部结算，共 85635 Token、183 秒。最终审核返回且通过发布门槛，发布 5 条分栏结论，结果为 `partial`。真实规划漏掉原题要求的单组数字示例，联合阶段仅有两个目标，两份联合草稿都因公开字段含内部引用标识而被拒。另有三条分栏事实的审核返回格式无效。原服务已恢复，既有任务与记录均核对一致。[候选装载](deep-research-evidence/comparison-protocol-notes-candidate-load-20261120.json) · [运行记录](deep-research-evidence/baseline-comparison-v25-real-20261120.json)

复查保存的审核响应，三个条目的 `reasonParts` 共五个对象重复使用 `text` 键。严格解析拒绝是预期行为，不能通过普通 JSON 解码静默覆盖其中一个值来挽救审核。人工核对仍发现已发布分栏把三组数据全部罗列，并称原文未明确说明协方差表示与正半定性的关系。部分发布不等于满足单组示例、证据边界或最终科学验收。

## 同平台基线与表注绑定

第 15 版在写作输入中标出同版可见表注支持的重训基线，并在匹配示例引用该表时要求同时绑定被标记的行和原表注。原有行列引用标识保持一致。没有明确、唯一表注的来源继续进入通常的同组表格和语义审核。100 项针对性测试通过，覆盖正常、普通基线、漏引表注、异论文表注和否定表注。

v24 保存证据的回放保留 7 条必需证据，最终联合输入 23865 字节。两次独立验证均选中 LightGaussian 表 1 带星号的 3D-GS 重训行和 LightGaussian 行，引用表注支持 A6000 配置。旧响应使用未标记的行，在新规则下被拒。第二次建议补上引用，但仍含当前证据无法确证的论文级显存缺席陈述。独立调用未发布任何结论，完整科学验收仍待完成。[实测记录](deep-research-evidence/comparison-v24-protocol-isolated-20261120.json)

提交 `a3181e10b` 的 500 模块全量离线回归通过 9733 项，9732 项基准用例全部保留。[全量回归](deep-research-evidence/comparison-protocol-notes-host-full-20261120.json)

## 联合比较的三项独立输出

第 14 版保留研究计划原有目标和来源权限，将显式区分数字示例与建议的复合联合目标拆为两条可分别验证的写作任务。v24 保存证据产生三个联合输出，保留原 7 条必需证据，请求为 23888 字节。同组表格对照须用同一证据、数据组和相同指标，建议须用独立建议类型。未引用显存实测时，建议须说明先实测再选择。完整性检查会逐项记录两类交付的缺口。

两个单阶段真实响应均选中 LightGaussian 表 1 的同组双方法数值。用最终规则回放，第一份按文件大小推荐方法的建议被拒，第二份先在同平台和同数据集实测峰值显存、再据结果选择的建议通过结构检查。两份数字示例仍使用没有星号的 3D-GS 行，表注只对带星号的重训行明确说明同平台条件。科学内容尚未验收。[真实响应回放](deep-research-evidence/comparison-v24-split-joint-isolated-20261120.json)

现有表注索引在同版可见证据中定位到 `E13` 表的第 9 行 `3D-GS * [16]` 和唯一候选表注 `E20`，下一步把该定位用于写作和核验，避免将普通行误认为同平台重训结果。提交 `05b7038ba` 的全量离线回归通过 9732 项，覆盖 500 个模块，9729 项基准用例全部保留。[全量回归](deep-research-evidence/comparison-split-joint-host-full-20261120.json)

## 联合比较交付检查

第 13 版在用户明确只需一组数字示例且计划将数字示例交给联合目标时，优先为联合阶段加入可绑定的表格证据。分栏保留定性描述和必要的方法、成本条件。即便计划为组合目标引用的是建议部分的原文，也会核对同一用户问题中明确的例子数量。联合正文给出实际方法名，引用标识只在相应引用字段中使用。

复用 v24 保存的候选证据及已观察到的必要证据身份进行离线回放。联合请求为 23736 字节，小于原 24000 字节窗口，保留 7 条必要证据，两个目标各可选 134 个结构化表格单元。复用 v24 原模型审核时，服务器在原审核记录之外保留 2 个未交付的联合目标，不将单篇事实重新分配为联合结论。177 项针对性回归通过，内容质量仍须经真实输出核验。

使用相同保存数据独立验证联合写作一次。两条草稿正常返回，8 处表格引用均通过身份和权限检查，无内部标签进入正文。内容核对仍未通过，原计划把数字示例和显存建议合并到只允许输出一条主张的联合目标。模型把建议写成论文报告的事实，并用文件大小推断显存适用性。需分别组织可比性判断、同口径数字示例和条件建议，再验证三者能分别获得原文支持。[联合写作验证](deep-research-evidence/comparison-v24-joint-isolated-20261120.json)

提交 `3d74d60ca` 的全量离线回归通过 9729 项，覆盖 500 个模块，9726 项基准用例全部保留。[全量回归](deep-research-evidence/comparison-joint-delivery-host-full-20261120.json)

## v24 复审容量回放与内容抽查

第 12 版在审核输入放不下时，先仅在本地重新拟合，使用 3500 Token 输出预留和原服务端预算。v24 的复审输入 20808 字节可放入调整后的 21051 字节窗口，保留全部 9 条必需引用证据及 8 项检查。超过该窗口、模型输出截断和账本准入拒绝仍按失败处理。107 项针对性回归通过。

使用 v24 原始修订稿做了两次独立运输验证。首次探针遗漏正式运行的关闭思考选项，耗尽输出上限。按正式选项复测一次，模型以 1162 输出 Token 完整返回，实际使用 7784 Token。该次审核虽标记全部要求已覆盖，但人工核对发现答案只有两篇各自的分栏事实。联合阶段没有收到任何可绑定的结构化表格单元，两条联合草稿都因正文出现内部来源标签而被拒。单组同口径基线对照和显存受限建议仍未交付，不能计为内容通过。[复审证据](deep-research-evidence/comparison-v24-compact-audit-isolated-20261120.json)

用保存的联合阶段数据逐字重建 23968 字节请求。仅保留原必需证据时为 15925 字节，逐个加入任一现有表格证据时为 18414 至 18829 字节，均可放入原 24000 字节窗口。这表明应先改善联合阶段的表格候选排序和完整性核对，再提交下一次整链路比较。

提交 `0b7b2df83` 的 500 模块全量离线回归通过 9726 项，9724 项基准用例全部保留。[全量回归](deep-research-evidence/comparison-adaptive-audit-host-full-20261120.json)

## v24 真实比较与复审容量

新版提交一次，14 次模型调用全部结算，共 74425 Token、140 秒。三阶段写作完成。初次事实核查通过七条，整答审核正常返回并判为 `checked`。修订响应以有效 `items` 对象返回，剩余一条通过逐条核查。最后复审完整输入需 20808 字节，当时准入上限为 19149 字节，未发送复审。运行未发布主张，结果 `inconclusive`。原服务及既有记录已核对恢复。[候选装载](deep-research-evidence/comparison-paper-assignment-example-candidate-load-20261120.json) · [v24 运行记录](deep-research-evidence/baseline-comparison-v24-real-20261120.json)

补齐新版修订的原答案保留分支。用 v24 保存数据离线核对，初次通过核查的七条主张仍绑定同一整答审核；八条修订稿不可沿用这份审核。新增图执行回归覆盖该分支，相关 109 项通过。复审容量和最终报告的人工内容验收仍待完成。

## v23 两处上游修复

新比较任务使用第 11 版写作契约。单篇分栏接收本篇的分栏目标、读者级别和可引用证据。用户明确只要求一组基线数字示例且计划将其分配给联合目标时，单篇分栏保留定性观察和必要的方法参数，联合阶段负责该组数字示例。联合阶段仍接收原问题和全量研究目标，整答按原问题验收。修订阶段按模型接口的 `items` 对象返回，并给出 `conditions` 的合法键值示例。v23 原始响应在该字段内返回一条无键名的说明，服务器仍拒绝这份原始响应。

离线用 v23 的原始阶段记录逐字重建全部三段请求。以相同目标、证据及许可重新渲染，两个分栏请求分别从 23970、23986 字节缩至 21542、21554 字节，联合请求仍为 23999 字节且逐字一致。第一次独立原始 3DGS 探针的四条分栏草稿全部只涉及原始 3DGS，但仍罗列了过多基准数字，促成了上述数字示例分配。该探针没有发布成果或核验科学结论。

加入数字分配后，以同一单篇输入独立复测一次。返回四条有效分栏草稿，引用均在许可范围内。两次单篇探针均没有提及另一篇论文，第二次没有抄列基准表格数值，保留了必要的训练和渲染条件描述。150 项针对性回归通过。两次独立探针均未修改任务与运行数据，结果仍须经过实际联合生成、修订、事实和整答核验。[单篇探针](deep-research-evidence/comparison-paper-assignment-isolated-p1-20261120.json)

提交 `c93a928d6` 的 500 模块离线回归通过 9724 项，9721 项基准用例完整保留。[全量回归](deep-research-evidence/comparison-paper-assignment-example-host-full-20261120.json)

## v23 真实比较结果

第 10 版候选已装载，运行源码哈希与离线回归一致。沿用原题和两篇公开论文提交一次。12 次模型调用全部结算，共 65426 Token、186 秒，无外部检索，无自动重试。八条草稿全部被逐条事实核查拦截，其中四条从局部材料推断另一篇论文缺少信息，另四条语义支持未确定。修订响应结束正常，但未形成有效 JSON。

本轮没有主张通过事实核查，整答审核未调用，所以这次真实运行尚未验证新版整答响应是否能够完整返回。比较结果仍为 `inconclusive`。原服务已恢复，任务、运行及调用记录核对一致。下一次整链路运行前，先验证来源局部写作能否生成仅归属本篇且独立可核验的陈述，并用保存响应检验修订输出解析。[候选装载](deep-research-evidence/comparison-compact-final-review-candidate-load-20261120.json) · [v23 运行记录](deep-research-evidence/baseline-comparison-v23-real-20261120.json)

## v22 后续整答审核输出修复

新建比较任务使用第 10 版写作契约。整答审核的普通检查仅返回判定、答案绑定和该项要求的过程或限制定位。支持性研究豁免和整体一致性问题仍需专门理由。已有任务按原契约读取。

用 v22 保存的计划、两条已通过事实核查的主张和证据离线构造审核请求。新版与旧版提供给审核的决策数据完全一致，均包含 8 个检查及 20 条证据。真实截断响应在两版均判为 `invalid_response`。模拟的新版完整缺失判定成功解析，保留 5 个覆盖缺口。该回放没有调用模型，不能替代新的实际比较验收。

500 个模块共 9721 项完整离线回归通过，9711 项基准用例全部保留。回归在修复提交前开始，证明中的 `sourceCommit` 指向启动时的父提交。源文件快照哈希核对一致，本次修改的 10 个 Python 文件与 `3eb6fccba` 的提交内容逐一核对一致（统一换行符后）。[全量回归](deep-research-evidence/comparison-compact-final-review-host-full-20261120.json)

## v22 初审、修订与整答审核真实验证

候选 0b8c992c0 全量离线回归 9711 项通过，9708 项旧用例全部保留。v22 一次提交，16 次成功模型调用、84500 Token、191 秒。三阶段写作完成，初审未遭遇 v21 的准入停止，三批修订均结算，另完成一次修订建议核验。

整答审核已发送，模型在一项理由中重复同一短语 171 次，4682 个输出 Token 用尽后截断。原始响应保留，审核判定未通过，共两条逐条核验结果仍被发布门槛扣留。其余草稿还存在从引用推断论文缺席、表格条件和显存建议等问题。当前结果 inconclusive，不能计入完整比较通过。原服务已恢复，全部现有任务、运行与调用记录一致。

[全量回归](deep-research-evidence/comparison-compact-initial-review-host-full-20261120.json) · [装载核对](deep-research-evidence/comparison-compact-initial-review-candidate-load-20261120.json) · [v22 运行记录](deep-research-evidence/baseline-comparison-v22-real-20261120.json)

## v21 初审核验容量修复

候选 0b8c992c0 合并重复的事实范围、比较及证据路径说明。v21 原先被拒的观察条件核验输入从 27023 降到 18620 字节，保留原论断与全部 7 条证据，逐项相同。按原已结算账本，生产 SQLite 确认可预留 23644 Token，投影总量 95561，低于原 100000 上限。历史版本五个已发送请求仍逐一匹配。

241 项相关离线回归通过。相同判定数据在新旧路径得到相同核验结果，越界来源和缺失比较核验仍被拒。单次准入回放未调用模型，完整比较仍需实际形成合格报告。

## v21 写作格式与核验准入

候选 3c14b8676 通过 9708 项全量离线回归，全部 9706 项旧用例保留。旧 v20 的三个写作请求逐字可复现。v21 只提交一次，13 次模型调用、71917 Token、134 秒，三阶段均完成写作。两个论文阶段各四条格式有效草稿，v20 的论文阶段类型和表格数组错误未复现。联合阶段仍有一条表格引用被拦截。

五个原始初审请求身份在离线回放中全部匹配。下一请求预留 32047 Token，若准入则投影总量 103964，超过 100000；普通池投影 66944，超过可用 62980。原错误显示 `modelCalls`，真实阻断为预留容量。系统保留逐条判定，但没有完成整答审核，结果为 inconclusive，无可发布科学结论。两条暂时通过逐条核验的草稿仍有跨论文表述和测量含义需要人工核对。

原服务已恢复，当前任务、运行和调用记录一致。[全量回归](deep-research-evidence/comparison-explicit-stage-host-full-20261119.json) · [装载核对](deep-research-evidence/comparison-explicit-stage-candidate-load-20261119.json) · [v21 运行与准入回放](deep-research-evidence/baseline-comparison-v21-real-20261120.json)

## v20 写作输出格式回放

候选 3c14b8676 给出完整 JSON 条目示例，分别明确论断类型、正文分支和扁平的表格单元格引用。用原有来源权限回放 v20 原始响应，五条非法表格引用及另外三条非法论断类型均被分别拦截。原始响应完整保留，三条联合草稿仍须独立科学核验。159 项相关回归通过。

v19 必需证据回放的三阶段最低输入分别为 17231、22450 和 16053 字节，全部低于 24000 字节上限，新旧必需数据包逐项相同。三次受控写作请求均通过隔离的生产账本预留，本次回放没有真实模型调用。

## v20 写作阶段真实验证

候选 71bd520b7 通过 9706 项全量离线回归，原 9705 项全部保留。v20 一次提交，16 次成功模型调用、72152 Token、225 秒。两个论文阶段和联合阶段都在 24000 字节内完成发送，保留 34 个必需证据包，写作阶段的 v19 容量问题没有复现。

这次最终结果为 inconclusive。两篇各返回四条候选，八条均误把正文分支名 `prose` 填入论断类型，其中五条的 `cellRefs` 还带有整行结构。系统在阶段权限检查或正文编译时排除这些条目。联合阶段留下三条草稿，分别在泛化边界、评测条件和显存建议的核验上被拒，未形成可发布结论。修订需要 10883 字节，剩余窗口 8248 字节，未发送。原服务已恢复，任务、运行和调用记录一致。

后续验证应先用保存响应区分两种结构故障，用明确的完整行示例固定论断类型、正文分支和 V 引用的线协议。保留科学核验，避免把整行表格或不明论断类型自动改写成可发布内容。

[全量回归](deep-research-evidence/comparison-stage-policy-host-full-20261119.json) · [装载核对](deep-research-evidence/comparison-stage-policy-candidate-load-20261119.json) · [v20 结果](deep-research-evidence/baseline-comparison-v20-real-20261119.json)

## v19 写作容量修复

候选 71bd520b7 只压缩比较写作的重复指令。用 v19 保存证据运行生产写作编排，三个阶段分别保留 10、10、8 个必需证据包。第一篇的最小请求从 19239 降到 16597 字节，第二篇从 24458 降到 21816 字节，联合阶段为 15419 字节，窗口仍为 24000。双方的必需原文、上下文、目标及权限逐项一致。

三次写作请求使用真实 SQLite 账本预留，并用 v18 对应阶段的已结算 Token 作为压力回放。112 项相关回归通过。回放使用受控模型响应，实际写作结果见 v20。

## v19 写作输入容量定位

候选 8b517b5de 的 9705 项全量离线回归通过，保留全部 9702 项旧用例。v19 只提交一次，6 次模型调用、19345 Token、95 秒。已取得 57 条证据，含 4 条结构化表格证据。所有已发送请求均有已结算结果，写作因证据包容量不足未发送，联合修订及整答审核都未触发。原服务已恢复，任务、运行和调用记录一致。

复用 v19 的输入，生产写作准备阶段重现容量拒绝。第一篇 6 条必需证据的请求为 19239 字节，第二篇 11 条必需证据的请求为 24458 字节，窗口为 24000 字节。第二篇的空证据请求仍占 13220 字节。保留原文与目标，优先压缩写作请求中的固定提示结构，再回放两篇和联合阶段。

[全量回归](deep-research-evidence/comparison-joint-repair-host-full-20261119.json) · [装载核对](deep-research-evidence/comparison-joint-repair-candidate-load-20261119.json)

## v18 联合修订准入与成果保留

候选 8b517b5de 将联合修订的重复提示、检查说明和内部标识压缩，保留两个目标、冻结要求、两条必需证据及其上下文。在 v18 已结算 85645 Token 的原账本压力下，旧请求需要 13604 字节，超出 9235 字节窗口。新请求为 9073 字节，经生产 SQLite 预留 14193 Token，投影总量 99838，低于原 100000 上限。

单纯推迟初次整答审核的离线对照显示，即使第三批零成本，最终审核仍需要 18603 字节，超过当时的 17435 字节窗口。本候选保留既有审核顺序。合并后的报告若因预算无法完成重新审核，仍可保留此前通过一致性审核且正文、表格摘要匹配的报告。新修订继续留在检查记录中。

192 项相关离线回归通过。本次回放未发送模型请求，已证明联合修订的准入和此前成果的保留，仍需验证新增修订复核与整答审核能共同完成的真实场景。

## v18 修订回放

候选 2cb4b4dc7 的新比较修订复用首稿的表格单元格编号，服务端依据已提供且在本条引用中的单元格生成精确坐标。机制解释可以明确返回空单元格列表。155 项相关离线回归通过。

从 v18 修订前的保存状态和原 Token 账本回放，旧路径重现两条修订。第一条正文讲额外处理成本，却带了 12 条引文和 20 个无关表格单元格。第二条是机制解释，却把 3 条普通段落声明为表格坐标。新版用受控响应保留正文与必要引文，两条都进入独立语义复核。第一条经生产复核渲染器测得 14460 字节，旧响应为 33029 字节，上限为 24000 字节。

联合结论修订仍超过原预算下的 9235 字节窗口。回放未调用真实模型，尚未建立新版生成质量、联合修订容量或完整比较通过的证据。

## 2026-11-19 v18 比较开发验证

候选 5e80ea386 通过 500 模块、9702 项完整离线回归，保留全部 9699 项旧用例。v17 保存记录通过生产账本重放后，新整答审核输入保留 8 条必需证据，实际预留 28018 Token 后预计总量 99735，原上限 100000。

v18 仅提交一次。15 次模型调用、85645 Token、224 秒，完成整答审核，结果为部分完成。两篇论文各取得两条结构化表格证据。任务中可重新读取包含 6 条通过系统核验结论的报告及版本成果，完整比较仍未通过人工验收。原服务已恢复，全部现有任务、运行和调用记录一致。

两次修订均返回。其中一条的表格绑定超出所引证据，另一条的复核输入为 33029 字节，超过 24000 字节上限，未发送复核。第三批修订也在发送前因容量不足停止。接下来用保存输入分别核对修订证据绑定与单条复核负载。报告仍待补齐双方机制、渲染速度可比条件和显存受限建议。

[整答审核回放](deep-research-evidence/comparison-v17-final-audit-admission-20261119.json) · [完整回归](deep-research-evidence/comparison-complete-audit-host-full-20261119.json) · [装载核对](deep-research-evidence/comparison-complete-audit-candidate-load-20261119.json) · [v18 结果](deep-research-evidence/baseline-comparison-v18-real-20261119.json)

## 2026-11-19 v17 比较开发验证

候选 f1ae55445 的500模块9699项完整离线回归通过，原9680项用例全部保留，源码与执行器一致。装载前后原任务、运行及调用记录一致。v17 单次执行，13次成功模型调用，71717实际Token，276秒，结果 inconclusive。原服务恢复后全部记录一致。

两篇论文共4条结构化表格证据进入证据库，写作输入包含94个表格坐标。9条草稿中4条通过逐条检查，5条被扣留。最后一次审核耗时109秒、输出6445 Token，修订因时间不足未发送。整答审核输入需22879字节，剩余预算仅容纳21407字节，整体一致性未确认，4条结论均未发布。

[完整回归](deep-research-evidence/comparison-evidence-repair-legacy-fixed-full-20261119.json) · [装载核对](deep-research-evidence/comparison-evidence-repair-candidate-load-20261119.json) · [v17结果](deep-research-evidence/baseline-comparison-v17-real-20261119.json)


## 2026-11-19 比较表格读取修复

v16第一轮检索返回了一条带结构化表格的来源。使用当时的候选集和依赖步骤重放，旧排序精确复现12次读取及其顺序，结构化表格读取和证据均为0。存储、画质和速度要求位于后续步骤，未进入当前步骤的读取排序。

新比较运行可参考后续测量要求，为已检索且当前可读的表格预留有限的优先位置。原读取上限、材料权限、当前步骤的证据绑定和依赖判定仍适用。使用旧记录中的原始检索片段重放，新排序在同样的12次读取内取得1条结构化表格证据。78项相关测试通过。[离线回放记录](deep-research-evidence/comparison-frontier-table-read-v16-20261119.json)。

此次回放覆盖首轮已有检索候选及原文提取。另一篇的表格未进入该轮候选集，后续取证、数值审核、显存建议及修订预算仍需验证。

## 最新候选及真实结果：初审直答与v16（2c5f3b139）

新策略3对符合原eligibility的小批事实初审使用既有修订审核式的直答路由，输出最多4000Token，提示和全部判定字段不变；旧策略、长目标和其他任务保留原路由。时间准入、未知请求及独立来源审核仍有效。合并编码在v15草稿仅省约300个预留Token、部分请求增大，已撤回，未加入生产。

相关194项通过；最终500模块9680项完整离线回归通过，0失败/错误/跳过，旧9654项全部保留，源码/执行器一致，总耗时456.28秒。候选装载核对源码与全部旧记录身份一致。v15同一草稿原型仍为3批，第三批预留31936降到27744；在保存68398消耗压力下，经原普通池回退可准入为96142，不扩大预算。这是单次准入证据，不证明完整修订与终审预算。

v16仅提交一次，12次模型调用全部succeeded，61168实际Token、127秒，completed + partial。10条草稿中模型审核接受3条、扣留7条，初审3批及整答审核均完成。修订被普通池准入拒绝（投影normalTokens59722超过50000），没有实际发送修订，完整比较未通过。

本轮证据42条、结构化表格0条，三阶段保全33组冻结必要证据，但必要组合完整不代表已取得所需表格类型。一个论文目标引用越权被编译拒绝。模型接受的存储大小到显存建议存在科学疑点，原始训练/渲染实现亦未充分回答额外处理成本；3条模型接受结果不等于人工科学认可。缺席判断及数值归属等仍有拒绝。原服务已恢复，全部当前记录一致，无新增调用。

证据：[最终9680项完整回归](deep-research-evidence/comparison-direct-review-full-20261118.json)、[装载核对](deep-research-evidence/comparison-direct-review-candidate-load-20261118.json)、[预算容量回放](deep-research-evidence/comparison-direct-review-capacity-v15-20261118.json)、[v16真实结果](deep-research-evidence/baseline-comparison-v16-real-20261118.json)。下一步离线定位表格获取缺口、建议审核误接受及修订普通池容量；不立即进行同题付费重跑。原目标保持未完成。

## 最新开发增量：局部贡献与全局研究目标（65cfec17d）

新运行写作策略3将完整问题、指令层和冻结目标/验收条件集中于requestContext；单论文目标直接分派本篇与当前维度，goalChoices仅链接原目标，不再重复要求双方比较。综合目标保留完整问题。策略1/2行为不变，新旧输入快照不能互换。新策略继续来源物理隔离、初审预算停止保留和独立审核，不推断已满足原问题。

9模块245项相关回归通过。v15实际材料经生产生成主图离线重建：三阶段均不超过24KB，保留全部28组必要证据、8个论文目标和2个综合目标；旧策略2请求与保存原请求完全一致。响应为null fixture，不能据此认定新生成质量改善。

初审容量原型发现：32KB窗口构造3请求、各预留上界合计94788；24KB变成4请求、合计126598。因此不把24KB初审缩窗作为生产修复。此为输入和输出上限预留，不能当成实际Token消费；两次真实已结算审核输出各6232/4920Token，正文仅1611/1831字节，后续需要对审核推理路由及重复输入做有界能力/容量判断，不能直接削减输出上限或放松事实检查。生成、初审、修订、复核及终审的整轮预算仍未验收通过。

证据：[职责结构回放](deep-research-evidence/comparison-local-contributions-v15-20261118.json)、[初审窗口容量比较](deep-research-evidence/comparison-initial-window-capacity-v15-20261118.json)、[245项相关回归](deep-research-evidence/comparison-local-contributions-related-20261118.json)。无Provider发送、无真实账本修改。候选尚未全量、装载或真实验证；整体Goal继续active。

## 最新开发增量：初审预算停止保留（e230bb473）

新比较策略2在后续初审批次预算准入拒绝时，持久化已完成的规范化判定，其余条目标为尚未审核；停止额外修订和整答审核。SQLite重开只读复用原判定，输入变化拒绝复用；未知请求仍抛出，旧策略和修订路径保留原异常语义。部分表达式子项不能提升为父结论通过。发布只包含已核对内容，并明确完整比较尚未完成，结果为partial或inconclusive。

8模块211项相关回归通过，0失败/错误/跳过；包含生产verify、SQLite重开及生产publish/outbox路径。保存v15两个审核请求身份一致，下一请求仍被原预算拒绝，无Provider发送、无真实账本改动。此候选尚未全量、装载或真实验证；不替代下方ec9a2f68a的工程身份，也不计完整比较验收通过。

证据：[初审预算停止相关回归](deep-research-evidence/initial-review-budget-stop-related-20261118.json)。下一步仍是整轮容量与任务职责联动修复，未立即进行同题真实重跑。

## 当前代码、验证与运行边界

最新诊断已完成：[十条草稿、显示正反例与修订过程](DEEP_RESEARCH_COMPARISON_DIAGNOSIS_20261118.md)。确定性表格显示阻断已复现；出版版本标签尚无可信元数据，不直接算误拒；修订两次实际发送，先空返回、再照抄，第三批因动态窗口不足停止。生成/核验/修订实际使用Pro，不再基于单条Flash调用推断全程模型。

当前候选2c5f3b139已通过9680项/500模块完整离线回归，全部9654项历史用例保留，源码/执行器一致；装载及全部旧记录核对通过。策略3的v16已仅提交一次，completed + partial，61168实际Token、127秒，完整比较未通过；原服务已恢复。执行顺序见[开发复审与收敛方案](DEEP_RESEARCH_DELIVERY_PLAN_20261118.md)。

| 项目 | 当前证据 | 边界 |
| --- | --- | --- |
| 上次完整回归 | 源码2c5f3b139完成9680项、500模块，0失败/错误/跳过，旧9654项全部保留，源码/执行器一致 | 仅证明离线工程回归；唯一警告为既有PyPDF2弃用提示 |
| 候选装载 | 2c5f3b139源码及全部旧记录核对；规划6、审核2、写作3 | v16结束后已恢复原服务；旧记录不升级 |
| 最新真实验证 | v16单次提交，12调用全部succeeded，61168实际Token、127秒，completed + partial | 初审及整答审核完成，修订预算准入拒绝；表格证据0，模型接受3条仍有科学疑点，完整比较未通过 |
| v9主要失效 | 首稿6条；新手化改写扩大两条单论文机制的对象并改变成本单元格主题，引用仍为原局部证据；一条审核未启动 | 修订因证据17558字节超过14640上限而skipped_budget；不能放松事实审核换完整结果 |
| 服务恢复 | v16原服务恢复已确认，全部当前记录一致，恢复新增调用0 | 历史未知请求冻结，不自动重发 |
| 缓存回放 | 103项相关检查通过；保存读取上下文经新建离线缓存回放，36条证据中3条字符拒绝保持失败，增量后54条，重复执行无新工厂调用 | 回放未调用真实PDF页工厂或模型，不计科学质量通过；上方全量另有独立证据 |

证据：[9559项完整回归](deep-research-evidence/scoped-comparison-completion-host-full-20261117.json)、[本批装载](deep-research-evidence/scoped-comparison-candidate-load-20261117.json)、[9545项历史回归](deep-research-evidence/rejected-source-journal-full-20261117.json)、[本批候选装载](deep-research-evidence/source-journal-candidate-load-20261117.json)、[D2-v8真实结果与恢复](deep-research-evidence/baseline-comparison-v8-real-20261117.json)、[拒绝状态缓存回放](deep-research-evidence/rejected-source-journal-v8-replay-20261117.json)。[D2-v9真实结果与恢复](deep-research-evidence/baseline-comparison-v9-real-20261117.json)。原始论文、模型响应、任务快照及账户信息仅本地保存。

## v15终态与下一交付

下一批按[复审方案](DEEP_RESEARCH_DELIVERY_PLAN_20261118.md)执行：初次审核中断保留、整轮预算容量、局部任务与综合职责联动修复；不立即同题付费重跑。

精确离线回放复用了两次原审核响应，下一请求预留31936Token，投影总量100334超过100000，同时预留调用投影6次超过5次。错误只报告modelCalls 6/18，不能解释成实际支出或整体调用已经超限。已完成原始响应仍在账本，但没有初审检查点、最终报告或发布。共享问题与来源局部职责冲突及错误缺席推断仍需正反例核查；原始模型认可不作科学验收。

证据：[v15真实结果与恢复](deep-research-evidence/baseline-comparison-v15-real-20261118.json)、[下一初审请求精确准入回放](deep-research-evidence/comparison-v15-initial-review-admission-20261118.json)。

## 当前候选：分阶段比较接入主图（2026-11-18）

### 当前增量：物理阶段隔离与固定复核窗口（策略2）

- 新建小批比较运行选择comparisonAuthoringContractVersion=2。论文阶段只收到本篇材料，综合阶段只收到综合目标；不再把原始论文目标与双方综合放进同一请求。策略1继续原有合并行为，不升级旧运行；仓储新增该策略字段的值、类型与存在性保护。
- 生成窗口固定为24KB，不能随剩余额度变化而改提示；必要原文、上下文、表格及冻结目标仍必须完整容纳，否则在发送前拒绝。v14输入的两阶段原窗口总61214字节，三阶段32KB方案为91344；最终策略2（含完整边界语法）三阶段合计71899，仍完整保留24组必要证据，代价为增加一次生成调用。此为输入测量，不是Provider费用测量。
- verify_repair仅对新策略固定使用24KB窗口，沿用原审核器的完整目标拆批，不裁剪目标自身原文/上下文。窗口与账本消耗无关，恢复时请求身份不变；普通核验、旧策略、实验任务和其他节点不变，原总预算仍原子准入。
- v14修订的原单批预留34983，加已用65771达到100754；新固定窗口将完整目标拆成两批，单次预留21808/27620，分别以同一已用账本计算为87579/93391。空响应fixture不消耗真实费用，不能据此声称两次真实结算后或终审仍有足够预算；整轮成本和质量继续待验收。
- v13、v14两组保存输入均验证了必要证据完整、生产策略与原型布局一致，复核请求身份与24KB原型相同。相关1357项/73模块通过、源码前后一致；增加的实际三阶段主图、纯综合阶段、SQLite重开与无语义批准不得发布检查随36项模块集通过，随后6ef21732d完整9654项/498模块通过，旧9646项保留，源码/执行器一致，总耗时449.19秒。计数重叠不相加。
- v14综合边界输出字符串数组，而比较提示只给observedSettings空数组示例、未给非空元素字段。ec9a2f68a仅对新策略2加入已有完整边界语法（subject/attribute/value及命题格式），没有容错改写坏数组；75项针对检查通过，实际主图能编译非空对象，未获语义批准仍不发布事实。两组必要证据仍完整，v14旧策略请求逐字不变。该修正发生在前次全量之后，已独立完成最终9654项/498模块全量，源码/执行器一致，总耗时463.2秒。
- 全量期间源码冻结；新策略已装载并执行v15，终态失败，尚无新质量通过结论；原服务已恢复。

证据：[1357项相关回归](deep-research-evidence/comparison-isolation-related-20261118.json)、[v14结构与复核对照](deep-research-evidence/comparison-v14-isolated-structure-20261118.json)、[v13保存输入对照](deep-research-evidence/comparison-v13-isolated-structure-20261118.json)。全部为离线开发证据，不计独立验收。

阶段隔离候选完整回归：[6ef21732d完整9654项](deep-research-evidence/comparison-isolated-stages-full-20261118.json)。最终语法候选ec9a2f68a独立全量也已通过，源码身份分别记录。

最终候选证据：[ec9a2f68a完整9654项](deep-research-evidence/comparison-isolated-grammar-full-20261118.json)、[策略2候选装载](deep-research-evidence/comparison-isolated-candidate-load-20261118.json)。

### 修订增量（c52115643）

- 同一新比较策略按编译后的论文列和综合目标组织最多三批；无法适用时保留既有容量拒绝，不漏目标、不变更冻结问题。每批仍由原证据权限和拟合器分配引用，普通池、复核预留和总预算未增加。
- 新比较修订不再要求模型填写discardedDraftSpans，也不将失败草稿作为生成模板；原文、sourceContext、原始草稿和调用日志仍保留，冻结目标、数据来源及角色条件不删除。旧协议继续保留删除声明语义，新旧检查点身份不同，不允许互换重发。
- 明确记录每目标not_revised、unchanged或revised_unverified。照抄不当作新修订重复审核；改变引用或条件仍可以作为待核验修改。空返回/无效旧格式不自动重试，任何修改仍须独立核验。保留表格绑定时，重新生成精确显示条件；伪造显示条件冲突拒绝，不覆盖修正。
- 实际verify节点离线压力回放：从保存快照重建当前目标集，借用原前两次6366/7068Token消耗作为压力情景。旧策略在第三批上限12090字节时需要14230而停止；新三批实际输入21428/18071/12081字节，可完成请求构造。响应是空fixture，最终0条通过，不能据此证明新模型质量、第三批实际费用/耗时或独立复核与终审容量；也不是原v13请求身份复现。
- 核心123项与扩展1341项/72模块通过，计数重叠，不相加；扩展执行前后源码一致，0失败/错误/跳过。c52115643完整9645项/498模块通过；此后任务类型和访问级别边界修正为71362f2d8，107项针对检查通过，最终9646项/498模块全量通过，旧9645项全部保留，源码/执行器一致，总耗时496.11秒。各次完整回归期间均冻结源码。

证据：[1341项相关回归](deep-research-evidence/comparison-repair-related-20261118.json)、[修订压力回放](deep-research-evidence/comparison-repair-v13-stress-20261118.json)、[c52115643完整9645项](deep-research-evidence/comparison-authoring-repair-full-20261118.json)。下方保留前一批显示实现及验证边界。

最终证据：[71362f2d8完整9646项](deep-research-evidence/comparison-repair-boundaries-full-20261118.json)、[最终候选装载](deep-research-evidence/comparison-authoring-repair-candidate-load-20261118.json)。模型质量另由v14真实结果核对，不从离线测试或装载推断。

### 最新真实案例：v14（未通过）

- 两篇论文和24个必要证据组合均保留；原问题和来源映射正确，没有上游漏掉原始论文。P1阶段4条草稿含跨论文描述；P2_joint阶段为4个P2论文目标选择了P1的证据，全部按权限隔离，不根据文字猜测修正引用。综合可比性点的observedSettings字段无效，编译拒绝。最终5条草稿，初次0接受。
- 表格条件显示未成为本次主要拒绝；仍有未证实版本、论文缺席、派生15倍数值、报告归属和建议中的未绑定比较。建议还涉及跨来源口径和磁盘/显存推断，不能仅修显示就放行。
- 新修订实际执行2批并结算，3条为revised_unverified，2条not_revised；未出现把照抄当通过。生成了修订不等于事实成立：独立复核在调用前因总预估预留100754超过100000而拒绝，实际结算为65771，并未实际超支。整答仍not_checked，0接受，不能声称完整修订或科学质量通过。
- 原服务恢复、全部当前记录一致。下一步先在保存输入上评审“论文与综合阶段混合”是否仍适合：比较物理隔离的论文阶段/综合阶段与当前载荷及别名负担，并重建复核真实请求预留。停止重复增加提示或同题付费重现；不扩大预算、不改旧失败、不用5条部分草稿替代双方完整比较。

证据：[v14终态与恢复](deep-research-evidence/baseline-comparison-v14-real-20261118.json)。原始论文、模型回答及完整请求仅本地保留。

### 写作职责与原表条件（6c2cfa158）

- 新建小批比较运行显式写入comparisonAuthoringContractVersion=1，仅规划6/审核2启用。旧记录不补字段，不改旧请求或终态；实际v13旧输入经过主图重建，与保存的两个请求逐字一致。
- 来源阶段的直接任务限定为所提供的论文目标及jointTargets，完整原问题和指令层保留在requestContext；不再把跨论文整体命令作为每篇阶段的直接任务。出版版本不能仅凭用户问题建立。提示改变的质量收益尚未真实验证。
- 模型仍明确选择V单元格引用；程序只将选中项的原始数据组、方法、指标和值附入可见“原表测量”条件，不改正文、不翻译Mem/Size、不换单位、不选其他证据。普通数值、来源、语义、长度及整答审核均保留；声明冲突保留为拒绝，不能自动通过。
- 核心68项及50模块979项相关检查通过，计数重叠，不相加；相关检查执行前后源码哈希一致，0失败/错误/跳过。真实生成主图与SQLite重开测试覆盖条件保存、原响应不变、历史身份不可升级，以及无语义批准时不接受事实。
- 保存v13响应回放：旧输入29444/30022字节；新输入29411/31891字节，全部24个必要证据组合仍保留。阶段组合与部分可见证据发生变化，旧响应3目标因来源权限隔离，7条进入编译，其中5条获得精确测量条件。原cmp_2_0/4_0/5_0的显示拒绝消失，但缺席判断、条件推断和显存建议没有因此被批准。不能将旧10条与新7条作内容质量比较，也不能声称生成遵守新提示。
- 本批没有模型调用，原v13记录不变；未重跑全量、未装载。修订空返回、照抄和动态窗口不足仍开放。

证据：[979项相关回归](deep-research-evidence/comparison-authoring-related-20261118.json)、[旧/新主图与保存响应回放](deep-research-evidence/comparison-authoring-v13-replay-20261118.json)。下列为分阶段基础实现记录。

- 新服务端比较小批运行选择规划版本6，主生成节点保留候选至各阶段分配后，优先采用完整可容纳的两阶段方案；所有单论文及综合草稿仍进入普通事实审核、整答审核和原发布流程，不新增放行通道。旧1—5不升级、不重写请求。
- 发送前核对当前任务和所有论文权限，已有缓存也需重新核对；取消或预算耗尽不启动下一阶段。阶段输入窗口固定在初次快照，恢复时不因账本已消耗而重建不同提示或拒绝已收到的阶段。
- 已成功响应入账但阶段检查点写入中断后，真实TrackedLLMInvoker与SQLite账本可只读恢复原响应，首阶段不重发。第二阶段超时的unknown身份与未结算预留保持；重入不发送。人工改计划会归档旧阶段输入和原始响应至历史，不复用旧计划草稿，原调用账本不改变。
- v12实际材料直接通过主图生成、普通verify和publish节点及隔离SQLite/outbox：两阶段30000/31974字节、必要组合完整，受控两条原文草稿可合并；缺少语义核验时全部事实被扣留，最终inconclusive。重开后不重新生成、报告版本不变，重复发布仅一个outbox记录。
- 969项、50模块相关检查通过，0失败/错误/跳过，执行前后源码哈希一致；旧v12原生请求摘要和只读缓存保持。受控数据不代表真实模型内容、成本或耗时通过。
- 本批05bc4831e完整离线回归9627项、498模块通过，0失败/错误/跳过；旧9600项全部保留，源码与执行器哈希一致，总耗时450.66秒。唯一警告为既有PyPDF2弃用提示。尚未装载或真实验证；下一步核对候选装载，再做单次有界真实比较。不扩大18调用/10万Token/360秒。

证据：[主图与普通审核发布回放](deep-research-evidence/comparison-stages-graph-v12-replay-20261118.json)、[9627项完整回归](deep-research-evidence/comparison-source-stages-graph-full-20261118.json)。

## 当前开发：来源局部阶段输入与检查点（2026-11-18）

- v12材料离线比较：单次分组输入仍缺7个必要证据组合；两论文各自与综合三阶段均可保全。进一步测量后选择可完整容纳时将一篇论文与综合合并，减少一次生成；合并失败时保留分阶段方案，不删除任何目标或必要组合。
- 新输入准备器在每阶段分配前保留候选，分别限制20条与32000字节，禁止省略必要结构化表格；30个冻结必要组合逐一分配且完整。v12实际数据得到P2单论文阶段30000字节、P1及综合阶段31974字节，总61974字节；两个阶段均有表格目录，11目标全部保留。
- 检查点执行器保存阶段输入摘要和原始响应，收到响应后重开SQLite不再调用；未知请求不自动重发，唯有账本中原运行/节点/工具/完整原生请求身份唯一匹配且已succeeded的响应可只读恢复。取消或耗尽调用/时间预算会阻止下一阶段。
- 阶段引用只能来自本阶段实际提供的目标证据与表格引用；跨阶段引用隔离为未解决，原响应与拒绝原因保留，不猜测替换。外来/重复目标、截断或无效信封不自动重试。
- 859项、44模块相关检查通过，0失败/错误/跳过，执行前后源码哈希一致。实际v12别名映射、生产输入准备器、隔离SQLite执行器与最终普通比较编译有回放；响应仅为两条受控原文数据，其余目标null，不计模型质量或完整比较。旧v12实际生成请求摘要保持，只读缓存可取回同一已成功响应。
- 该独立模块提交时尚未接入主图；后续规划6接入及969项相关检查见上方记录。整批05bc4831e后续经9627项完整回归通过，见上方证据；尚无装载或新模型调用。18调用/10万Token/360秒不变；当前11次剩余与10次调用下界不证明实际整轮可行，额外建议审核/修订核验及真实Token和耗时仍受准入保护。

证据：[结构原型比较](deep-research-evidence/comparison-source-packet-prototypes-v12-20261118.json)、[综合合并原型](deep-research-evidence/comparison-source-merged-packet-prototypes-v12-20261118.json)、[生产输入/检查点回放](deep-research-evidence/comparison-source-stages-v12-replay-20261118.json)、[旧请求与只读缓存](deep-research-evidence/comparison-stage-cache-legacy-v12-replay-20261118.json)。

## 最新真实结果与结构诊断：D2-v12（2026-11-18）

- cc3d7f004经9600项完整回归和装载核对后，仅提交一次v12。9次模型调用全部succeeded，42853账本Token、144秒，结果inconclusive，无通过结论。原服务恢复，当前任务/运行/调用一致，无新未知请求。
- 新目标短引用有效，没有invalid_answer_target_goals；8个论文单元格因引用其他论文或混合来源全部被拒，3条综合点编译后因缺表格绑定被硬检查拦截。未发布含未绑定数值的建议。由于无接受条目，整答审核未调用，不能据此宣称逐项字段提示效果通过。
- 实际生成请求经生产节点及隔离SQLite重建，摘要与原调用完全一致：原证据64条、含4条结构化表格证据；输入31958字节、20条证据，其中E9/E10/E13标记tableDataOmitted，tableCatalog为0，缺4个必要导航组合。
- 离线原型仅关闭表格省略：输入31988字节、17条证据，保留3个表格目录，但必要导航缺口增至7。该原型没有修改生产政策，也没有模型调用或内容通过，不作为直接上线方案。
- 当前停止同题提示微调与付费循环。下一步离线比较按论文组织输入与按论文分阶段生成的结构方案，保留完整原问题、单论文来源权限、跨论文综合和全部必要证据。先测整轮调用/Token/时间、持久化及未知请求边界，再选实现；不靠增加预算、删除维度或仅关闭省略获得表面通过。

证据：[v12真实结果与恢复](deep-research-evidence/baseline-comparison-v12-real-20261118.json)、[装载核对](deep-research-evidence/goal-facts-shapes-candidate-load-20261118.json)、[原请求精确回放](deep-research-evidence/comparison-v12-input-replay-20261118.json)、[保留表格离线原型](deep-research-evidence/comparison-v12-retain-tables-prototype-20261118.json)。原始论文与模型响应仅本地保存。

## 当前候选收敛：整答审核逐项字段（2026-11-18）

- 仅新规划5/统一信封2生成的比较元数据携带checkOutputShapeVersion=1。整答审核新增逐义务、逐检查的精确字段清单，processLinks/limitSpans按原检查条件列出；不提供status、bindings、spans、reason或通过判断，原规范化和验收规则不变。旧元数据不启用。
- v11两次实际审核经生产audit_final_answer回放：旧请求摘要均与原调用一致，check_identity_mismatch和invalid_check_fields继续拒绝。新输入各23574/23958字节，均列出9义务、11检查，正文与全部已引用证据及上下文保持一致；未引用补充证据由20行减至18行以适应现有窗口。没有扩大预算。
- 840项、43模块相关检查通过，0失败/错误/跳过；新旧协议的真实生成节点、元数据触发、整答结构、权限/缺项/多字段/不当豁免与负面判断均有覆盖。受控响应测试不代表模型遵守新提示或科学内容通过。
- 本批和目标/建议修复合成稳定候选cc3d7f004，完整回归9600项、497模块通过，0失败/错误/跳过；9582项历史用例全部保留，源码与执行器哈希一致，总耗时455.45秒。唯一警告为既有PyPDF2弃用提示。该候选装载及v12单次真实验证已完成，仍未通过完整比较，原服务恢复；下述结构诊断为当前下一动作。

证据：[整答字段与v11旧请求回放](deep-research-evidence/comparison-check-shapes-v11-replay-20261118.json)、[9600项完整回归](deep-research-evidence/comparison-goal-facts-shapes-full-20261118.json)。

## 当前开发：目标呈现与建议内嵌事实（2026-11-18）

- 新服务端比较小批运行选择规划版本5、统一信封版本2：允许目标以G短引用和完整问题呈现，输出goalRefs由程序精确还原原研究义务。来源权限不变，外来/旧原始ID继续拒绝，不按生成文字猜测修复。版本1—4不迁移。
- 新比较路径对建议和推断中的表格测量执行硬检查，包括SSIM从一个值降至另一个值的限定写法。只在校验视图展开，不改正文、不换单位、不推断单元格；仍需确切引用和数据组/方法/指标条件，且不能代替语义审核。该策略读取当前输出类型，仅paper_comparison启用，不改变实验设计建议。
- v11真实输入经过生产生成节点及隔离SQLite：旧版本请求摘要与原调用完全一致。新输入31984字节、必要导航无缺失；新输出仅为明确选定的一条受控数据，其余null，不计完整比较或模型质量通过。
- v11原建议和证据不变：旧硬检查可进入候选，新检查因missing_table_bindings拦截。479项、22模块相关检查通过，0失败/错误/跳过；旧版本与新版本真实生成节点、短引用权限、指标双值绑定、动态输出类型和旧记录不可升级均有覆盖。
- 该479项为局部检查，后与整答审核逐项字段合并为cc3d7f004，经9600项完整回归通过，见上方独立证据；仍未装载或新增真实调用。

证据：[v11目标与事实检查回放](deep-research-evidence/comparison-goal-facts-v11-replay-20261118.json)。

## 最新真实结果：D2-v11（2026-11-18）

- 6a88077af候选经9582项全量及装载核对后，仅执行一次v11。14次调用全部确认succeeded，71549账本Token、194秒，结果partial；原服务已恢复，当前全部记录一致，无新未知请求。
- 统一信封接收两条综合答案，未调用整体新手化改写；但4个论文目标填入其他论文的研究义务、2个目标引用越权来源，6格隔离拒绝，最终编译4条。不得按正文猜测替换原错误ID或来源。
- 一次修订已执行并重新核验，最终保留一条原始优化事实与一条建议。建议含SSIM比较却无表格绑定，来源条件显示不足，并涉及尚未充分成立的显存推断；建议语义审核接受不等于这些内容已通过人工核对。本次不计科学内容通过。
- 初次整答审核check_identity_mismatch，修订后invalid_check_fields；均未形成有效完整性结论。不存在完整比较通过。
- 下一步用保存的真实响应定位目标/义务呈现、建议中嵌入事实的硬检查和整答响应结构，不立即付费重跑；不能放宽来源权限、自动改判或删除研究要求。

证据：[v11真实结果与恢复](deep-research-evidence/baseline-comparison-v11-real-20261118.json)、[候选装载](deep-research-evidence/unified-comparison-candidate-load-20261118.json)。原始响应仅本地保存。

## 新候选：统一比较输出协议（2026-11-18）

- comparisonPlanningContractVersion=4仅为新服务端比较小批运行选择，旧1—3不迁移。单论文单元格和综合结论统一使用answers中的targetId/obligationIds/point，null表达缺口；不再依赖两套不同的行结构。
- 每个实际可见的原文表格单元格由服务端生成固定V标识，绑定精确论文/版本、E引用、方法行、分组、指标和值。模型只选cellRefs，程序解析为既有tableBindings；不根据旧错误行号或数值猜测修复。隐藏行、越权/未引用标识、重复/陌生目标及公开正文中的私有标识被拒，正常目标不因另一目标坏引用而丢弃。
- 新版首稿直接承担指定读者的解释，不再调用整份新手化改写；必要长度处理、来源/事实/数值/语义和整答检查保留。旧改写请求及v10失败不改判。
- 精确绑定到有效时间单元格后，41m33s与41分33秒只在数值/显示校验中按同一完整单位序列比较。单位换算、错误行、34秒、无绑定及不完整序列均不据此通过；原正文和引文不改写，仍须独立语义审核。仅新协议运行启用。
- 保存v10材料经过真实生成节点及隔离SQLite：旧生成/改写摘要均与原调用一致。新输入31965字节、94个可见单元格标识，缺失导航分组从1降为0，路径只调用一次生成。新响应为一条明确选择的受控测试数据，其余目标null，不计模型质量或完整比较通过。
- 475项相关检查、随后45项最终针对检查通过，计数重叠，不相加。候选6a88077af现完成9582项、497模块完整回归，0失败/错误/跳过；9559项历史用例全部保留，源码和执行器未变，总耗时640.11秒。唯一警告为现有PyPDF2弃用提示。本批装载核对已通过，v11真实结果见上，仍未通过完整比较。

证据：[统一协议与旧请求身份回放](deep-research-evidence/comparison-unified-wire-v10-replay-20261118.json)、[9582项完整回归](deep-research-evidence/comparison-unified-wire-full-20261118.json)。该离线回放不含模型调用；后续v11单次验证及恢复另见上方记录。

## 当前开发增量：改写角色与修订容量

- 新运行将既有audienceMappedSourceContractVersion递增为5，比较单元格向改写传递论文对象、实际维度和未核实原始表达；综合结论与单论文分工区分。来源/版本与单元格不匹配时不发送改写请求，原草稿仍由后续审核处理。旧版本1—4不升级。
- 重复研究要求共享存储，每个目标可精确还原原要求；全部原文、上下文、表格及条件保留。v9实际节点与隔离SQLite回放中，旧生成/改写请求摘要与原记录均一致；新改写22307字节，原22236字节，仅增加71字节。
- 236项相关检查通过，0失败/错误/跳过。此为新源码局部/相邻验证；历史9545项对应8c6a74242；当前整批另有9559项独立全量证据，不能靠拼接局部结果代替。其后已并入本批9559项全量及装载；v10实际结果仍未通过完整比较。
- 回放使用旧模型坏响应，结构合并仍可能接纳其文字；新角色输入不证明语义遵守，原事实与整答审核不能省略。本轮不宣称改写质量或完整比较通过。
- 实际verify节点重现v9修订阻断：普通池剩22832，减输出7168与框架1024后输入限14640；拆批必要内容17558，差2918。总剩41158不等于普通池可用量。未调大任何上限，未发送模型请求。

证据：[改写角色与旧身份回放](deep-research-evidence/comparison-reader-scope-v9-replay-20261117.json)、[修订容量回放](deep-research-evidence/comparison-repair-capacity-v9-replay-20261117.json)。后续修订与首稿证据修正已并入本批，v10已完成核对；下一动作是保存响应上的结构方案评审，不立即付费复测。

## 当前开发增量：修订分工与首稿证据

- 新运行使用既有repairInstructionsContractVersion=5：重复原文/目标输入共享编码可精确还原；必需证据导航识别单元格维度，成本格优先处理成本原文。冻结目标和来源权限不变，已核实目标保留原引用保护。
- 无绑定草稿的缺失跨论文结论，不再转交已核实的单论文指标条目；事实保留，缺失仍在整答审核中未完成，不凭空生成通过状态。
- 保存v9输入的实际verify/repair预检通过三批输入，15626/15578/15423字节。五个实际目标按原公式预留6144输出Token，输入限15664。总预算与普通池上限未增加；发送前停止，不证明结算后整轮预算/时间可完成。
- 新比较运行comparisonJointReportsContractVersion=3统一直接报告对照的结论类型规则，说明一个数字例子不能代替其余定性单元格。匹配指标的可见表格中，显式指定方法行优先，其次论文作者标记的行；这只是导航，不判数值可比或事实通过。
- 实际节点及隔离SQLite回放：旧生成/改写请求摘要均保持；新版输入31894字节，仍在32000内。原始论文自身结果行从未选入变为选入，缺失导航分组从9降为4，不能称全部前提或完整内容通过。
- 修订相关707项、生成/表格相关84项分别通过；本批9559项完整回归与装载已通过，D2-v10已完成但内容未通过，原服务已恢复。

证据：[修订与首稿输入回放](deep-research-evidence/comparison-scoped-repair-v9-replay-20261117.json)。未新增真实模型调用，不计独立验收。

## 已完成的比较结构修复

- 人类明确列举的表格维度独立于模型的per_paper/joint研究分类。原研究义务、材料范围和权限不变，模型为单元格选择允许的实际研究义务，目标ID不证明覆盖。
- 每个论文单元格只有一个连贯维度答案或null，另有明确的综合答案槽位。不能提交任意增长的claims数组，不截断多余草稿、不补写缺失答案；容量不足在生成前停止。
- 规划版本3仅服务端比较小批策略启用时用于新运行。保存D2-v7输入重建出的旧版本2请求摘要与原调用完全一致，旧16条/上限10条的失败不改判。新版本回放得到四维度、两论文的8单元格与3综合槽位，输入31804字节，必需前提分组无缺失；空槽位保持unresolved。
- 处理成本原文从检索进入读取、原文提取及合成前提，不增加检索次数或读取上限。事实审核最多3目标合批，保持各自完整证据和独立判定；重复值仅以可精确往返的编码共享。
- 明确missing且无绑定的负面审核可省略空定位列表；不能补出covered或partial的依据。符合限定条件的已知事实错误先修订、独立核验，再做最终整答审核；修订失败也保留最终审核，未知请求不补发。

证据：[固定槽位与旧请求身份回放](deep-research-evidence/comparison-fixed-slots-v7-replay-20261117.json)、[成本材料传递链](deep-research-evidence/processing-cost-chain-replay-20261117.json)、[审核调度与无损输入](deep-research-evidence/comparison-repair-scheduling-replay-20261117.json)。结构回放与预算预览不能代替完整真实成果。

## D2-v8根因与当前修复

保存的36条原文缓存摘要全部匹配，来源身份、原文及定位没有变化。字符检查正确拒绝了3段含乱码的背景片段；原提取器将其存入日志，但重入时要求全部日志项的literal都为passed，因此把合法拒绝误当成状态损坏。

新增sourcePassageReuseContractVersion=3与字符检查版本1、直接提取版本3共同生效，仅新运行写入。缓存摘要同时绑定literal判定及字符拒绝原因，允许合法的failed状态继续作为失败保留；改变拒绝为通过、删除或伪造字符审计均会被拒绝。乱码原文不清洗、不升级支持，引用这类证据会在语义调用前被拦截。干净片段可继续增量提取，重复运行复用已有结果。

旧版本1/2沿用原摘要和校验语义，不迁移、不恢复D2-v8失败记录。新状态回放是在副本上重建新缓存，不是把旧运行改判通过。完整回归与装载现已完成，v9已进入生成，但本例55条证据中没有字符拒绝项；不能据此证明负面日志边界已真实复验。比较内容仍未通过。

## 最近开发案例

| 案例 | 实际结果 | 尚未通过的原因 |
| --- | --- | --- |
| D2-v6 | 11调用、68639账本Token、280秒，completed + partial | 缺完整双方比较、处理成本、可比性与选择建议；修订后核验预留不足 |
| D2-v7 | 6调用、27299账本Token、112秒，failed | 有效且未截断JSON包含16条草稿，超过分配10条；未进入事实核验 |
| D2-v8 | 3调用、9167账本Token、60秒，failed | 合法字符拒绝状态导致缓存重入失败；未进入生成 |
| D2-v9 | 10调用、58842账本Token、237秒，completed + partial | 改写越界、首稿缺格/综合结论、审核时间准入与修订证据容量；最终仅一格 |
| D2-v10 | 10调用、59683账本Token、246秒，completed + partial | 结论额外字段、表格行绑定错误、改写格式无效、VQ表述矛盾及修订容量；最终仅一格 |

这些案例均为开发材料，不计独立验收；各轮输入和执行路径不同，耗时差异不作为因果性能结论。证据：[v6](deep-research-evidence/baseline-comparison-v6-real-20261117.json)、[v7](deep-research-evidence/baseline-comparison-v7-real-20261117.json)、[v8](deep-research-evidence/baseline-comparison-v8-real-20261117.json)。

## v10后下一修改层次

[v10原始结果摘要与恢复](deep-research-evidence/baseline-comparison-v10-real-20261117.json)：首稿确有两条结论，但多带unresolved:false而被拒；原始论文Ours-30K行8写成7，LightGaussian Ours行10写成9。改写把retainedTableBindingIndexes放到顶层，整次未采用。修订输入12972字节上限下必要内容15486，仍拒绝，不能用v9预检装得下替代本次整轮可行性。

不立即追加同题真实案例。先评估统一生成/改写信封及服务端固定单元格引用，减少模型重复填写行号/指标/值；用保存响应经过生产节点核对结构、来源与语义边界。结论包含未建立缺席判断和磁盘体积代替显存的内容问题，不能仅宽容额外字段就判内容通过。41m33s与41分33秒的诊断也须独立核对，不自动改判旧案例。完整比较、实验方案及全部原验收门槛仍开放。

## 剩余交付顺序

外部全文预检（2026-11-20）：现用容器能力接口显示联网及全文已开启。对已用过的开发样本禁用缓存后，实际取得精确版本的摘要，PDF 通过格式与大小检查后在解析阶段失败。现用容器缺 `pypdf`。拿既有开发样本缓存中哈希一致的 PDF 对照，现用解析器退出为 `ModuleNotFoundError`，补齐依赖的断网镜像解析出 13 页、62,436 字符。实际工作区和调用账本未写入，现用服务未切换。另只读检查独立 H3，版本缓存清单和研究载荷均无命中。H3 未做联网请求，独立验收仍待正式运行。 [应用获取与隔离解析证据](deep-research-evidence/academic-acquisition-runtime-20261120.json)

2026-11-24 复测：通过现用应用的外部传输层和系统代理，从 arXiv 重新下载公开开发样本 `2403.17888v3`。本次绕过应用缓存，取得 24,830,200 字节，SHA-256 与冻结样本一致。同一份字节在断网的 `pypdf` 镜像中解析出 13 页、62,436 字符。未访问 H3 留出论文，未写应用缓存或研究账本，未调用模型。此检查验证现用获取链路和候选解析器在开发样本上的组合，H3 仍需从空任务完成实际发现、正文取证和报告验收。 [重新下载与解析记录](deep-research-evidence/academic-fresh-development-parser-20261124.json)

新建研究可在现有 DeepSeek 搜索后备链路上，把无版本的 arXiv 搜索链接交给 arXiv 元数据接口解析。仅确认了唯一明确版本后才获取该版本 PDF。用户钉住具体版本时，查询使用指定版本。搜索摘要和网页片段只用于发现候选，报告引用仍来自通过版本核对的原文页。后备解析与原有搜索共享本轮请求预算，失败请求及已取得的结果沿用原调用账本。

隔离容器使用模拟搜索结果和当前代理，真实查询公开开发样本 `2403.17888` 的 arXiv 元数据，再下载 `2403.17888v3` 的 PDF。下载哈希与此前的公开样本一致，抽出 9 条原文定位片段，第二次获取复用账本。73 项定向离线测试通过。该验证未调用 DeepSeek，没有访问独立留出题，也未改动现用研究记录。 [版本解析与全文获取回执](deep-research-evidence/academic-search-revision-runtime-20261125.json)

1. **P1 完整比较**。最新真实案例 v38 已到达联合生成和审核。系统可从成对原表行编译数字示例，但硬核验和全答审核暂未允许发布。版本 16 的保存输入重放已通过示例硬核验；v39 待真实复验。验收仍覆盖双方维度、同口径示例、可比条件、选择建议和完整报告。
2. **P2可执行实验方案**：保留共同起点、四组变量、预算、指标、主/交互效应与局限的完整科学要求。D3-v7（dr_run_6be8d7b2bac25c469987cd3acdf71b3d）及其他历史未知请求继续冻结，保留身份与预留，不重发、不换名绕过。旧D2-VQ-v1-v8与当前基线比较是不同案例，仍保持原未知记录。
3. **P3独立内容与真实产品闭环**：补齐原D1—D6/H1—H6对应未过门槛；独立材料不得参与调参。真实生成成果须完成打开、原文定位、追问、保存、编辑、找回与重开。既有前端43项、Java56项及隔离浏览器持久化证据仅保留原适用范围，人工上游不代替真实生成质量。
4. **P4发布**：最终稳定源码、相关检查、装载、兼容和必要故障回退、运行说明与PR收口。全部硬门槛满足后才退出草稿，不自动合并。

执行纪律：保存响应回放→相关集成检查→稳定候选一次全量→一次有界真实案例→完整成果审核；已知确定性错误不再次付费重现。每例继续受18次调用、10万Token、360秒限制，未知调用不自动重试。生产源码在全量与真实案例执行期间冻结；提交明确列出文件，保留并行交互任务的无关修改。

用户已省略旧项目导入、完整新手流程与独立Edge恢复；不重新加入。后续不调用Qoder，不因测试通过而缩小原设计边界。开发指导见[完成开发指导](DEEP_RESEARCH_COMPLETION_GUIDANCE_20261118.md)。

## 第 19 节案例验收核对

2026-11-28 新独立 H3 使用 MInference v1。首次从空材料任务运行，2 次 Luna 调用共 2,529 Token，arXiv 元数据请求发生 TLS 错误，未获取正文或发布报告。保留首次失败，在独立账本复现该错误并实际经系统代理下载固定版本 PDF 一次。26 页文件与评审件哈希一致，读到 23 段可定位正文，含第 5、6 页的方法段落。再次读取复用账本。新版在外部全文已开启时默认允许固定版本的 PDF 备用链路，部署可设 `DEEP_RESEARCH_PINNED_PDF_FALLBACK_ENABLED=false` 关闭。后续取证未追加模型调用，在线服务未切换，H3 完整的独立内容验收仍待通过。 [冻结题](DEEP_RESEARCH_MINFERENCE_EXTERNAL_HOLDOUT_20261128.json) · [首次回执及备用链路](deep-research-evidence/minference-h3-first-and-pinned-fallback-20261128.json)

同日用新独立 H3 从空材料任务单次实测 PyramidKV v1。经系统代理成功发现并下载指定版本，13 页、哈希与评审件一致，三处引文核对到方法第 5、6 页。8 次模型调用、26,869 Token、53 秒，发布 245 字的部分报告。正文解释分层分配和末尾窗口评分，遗漏逐注意力头选取并且未解释部分新手术语。整答审核把「注明取得的是摘要还是正文」对应的来源标签误判为无效。修复后用相同回执离线复核，来源标签和原两条主张均正确绑定，局部结论保持不变。原始验收结果仍为部分，未重跑或追加模型调用。 [冻结题](DEEP_RESEARCH_PYRAMIDKV_EXTERNAL_HOLDOUT_20261128.json) · [真实运行与审核回放](deep-research-evidence/pyramidkv-h3-first-and-access-label-replay-20261128.json)

PyramidKV 原写稿请求已经含有第 6 页逐注意力头选取的正文，但未把该段直接对应到「如何选取」义务。新版在同一版本的证据中将排名单位绑定到相应子问题，并要求解释陌生术语。复用原取证只调用一次 Terra，耗用 5,941 Token。223 字的草稿区分了各层分配容量与各注意力头按分数选取，保留末尾窗口，省略可选的 α 符号并解释「词元」。草稿五处引文逐字核对第 5、6 页，两条陈述均通过本地预检。仍需解释注意力头，明确丢弃的是键值缓存，独立语义及整答审核还未执行。原 H3 首次结果保持部分完成。 [单次写稿验证](deep-research-evidence/pyramidkv-selection-scope-synthesis-20261128.json)

复用上一步综合回执验证新手改写及审核。编辑保留逐头选择，解释注意力头，明确被丢弃的是缓存中的键值状态。4 次 Terra 共用 16,411 Token，整答审核完成，隔离报告仍为部分。独立审核指出新增的窗口长度超参数说明在该主张所引段落中缺少支撑。仅删除这句附带说明形成离线夹具后，沿用原引文和通过的 C1，再用 2 次 Terra、9,300 Token 核验 C2 及整答。审核认可多数选择步骤，但认为方法第 6 页式（3）的索引与文字描述之间存在歧义，C2 仍未发布。两次均复用综合结果和来源，未重复联网或自动重试。首个独立 H3 结果仍为部分。 [改写与两次核验记录](deep-research-evidence/pyramidkv-reader-scope-and-verification-20261128.json)

### 当前候选与复测顺序

- 候选 `1c5e6988f` 在断网容器中通过 ASGI 冷启动检查。D2 与 PyramidKV 的部分报告可重开，D3 旧未知调用仍只允许取消。三份运行载荷和 106 条调用记录逐项一致。新建待启动的比较与 2×2 实验核对了当前审核配置，未发出模型请求。PDF 冒烟检查确认 LightGaussian 表 1 仍定位在第 6 页。此项验证候选装载和历史读取，在线服务未切换。 [断网冷启动记录](deep-research-evidence/current-candidate-disconnected-startup-20261128.json)
- 同一候选覆盖 513 个模块的宿主离线回归，10,467 项中 10,466 项通过。唯一失败的测试仍把已启用的范围审核 v6 断言为非法。按引入 v6 的提交核对后更新测试，同时保留对旧版及未知值的检查，115 项相关复测全部通过。未修改生产代码或重跑整套，保留原全量结果和独立复测记录。 [完整回归与版本复测](deep-research-evidence/current-candidate-offline-regression-and-contract-recheck-20261128.json)

- 后端候选 `535a23900` 的 Python 离线回归通过 10,104 项，上一版 10,097 项全部保留。`01d093964` 的 Java 全量离线回归通过 171 项。此前候选 `f344b148b` 通过禁网冷启动，核对两次历史运行、86 条调用记录与 Luna／Terra 新运行配置。 [Python 回归](deep-research-evidence/openai-d2-audit-and-table-native-full-20261127.json) · [Java 回归及发布检查](deep-research-evidence/current-publication-and-rollback-20261126.json) · [候选冷启动](deep-research-evidence/openai-pdf-table-candidate-cold-start-20261126.json)
- 候选经配置的系统代理按标题向 arXiv 查询，下载公开开发样本的固定版本 `2403.17888v3`，提取 13 条可定位全文片段。二次读取复用账本，未再次联网。现用研究服务尚未切换到包含 `pypdf` 的镜像。独立 H3 仍须从空任务完成发现、全文取证、生成和人工核对。 [真实取证](deep-research-evidence/academic-title-search-candidate-live-20261126.json) · [现用解析依赖核对](deep-research-evidence/academic-parser-runtime-dependency-20261126.json)
- OpenAI 的项目密钥已通过真实调用确认可用。候选版新建研究使用 GPT-6 Luna 处理常规步骤，GPT-6.1 Terra 负责综合与核验。首个 D2 在隔离环境单次提交，15 次调用共 76,539 Token，生成部分报告。正文中 12 条引文均核对到对应原页，完整比较仍未通过。 [D2 首次 OpenAI 验收](deep-research-evidence/openai-luna-terra-d2-first-20261126.json) · [候选冷启动](deep-research-evidence/openai-pdf-table-candidate-cold-start-20261126.json)
- 首例的 15 条服务商记录与模型调用账本逐笔吻合。Terra 的 55,070 输入 Token 中，综合占 19,299，四次论断核验（含一次修订核验）占 17,608，两次整答覆盖核验占 12,514，修订占 5,649。后续同题复验同时记录各阶段实际输入、输出与调用次数，并逐项核对同条件数值例、速度可比性和内存受限建议。回放容量和历史费用估算不作为新版实测消耗。 [D2 分阶段消耗](deep-research-evidence/openai-luna-terra-d2-first-20261126.json)
- 用首例报告保存的 8 条论断重建初次核验请求。在现用协议下，将单批限制从 32,000 字节降至 28,000 或 24,000 字节，三批请求摘要及预算预留逐项一致。旧协议对照在 24,000 字节时多拆一批。保留现用窗口。回放以最终报告论断作输入，覆盖核验和修订未纳入，无真实模型调用。 [D2 核验窗口回放](deep-research-evidence/openai-luna-terra-d2-first-20261126.json)
- 模型调用账本现在保留服务商报告的缓存命中与写入 Token。Chat Completions 和 Responses 均覆盖，历史缺失值保留未知，研究预算仍按总 Token 结算。175 项定向回归通过，覆盖两种接口、用量缺失或不合法、落盘结算和原有传输。首例回执未记录这些字段，本轮未调用真实模型。 [OpenAI 缓存用量说明](https://developers.openai.com/api/docs/guides/prompt-caching)
- 缓存用量提交的首次本机全量回归有两条运行隔离用例继承了本机 OpenAI 设置，请求被测试拦截。测试现显式使用模拟服务商，离线网络拦截也覆盖 Responses。修复后 86 项定向用例和 10,097 项全量用例均通过。 [首次回归](deep-research-evidence/openai-cache-usage-native-full-20261126.json) · [修复后回归](deep-research-evidence/openai-offline-fixture-native-full-20261126.json)
- 2026-11-27，修复版 OpenAI D2 单次复测。16 次调用，72,738 Token，约 179 秒，比首例少 3,801 Token。服务商报告缓存命中 0、写入 66,908 Token，未核对实际账单。11 条草稿主张通过逐项核验，原表同数据组的 10 个单元格独立核对一致；表格引文的应用页码仍缺失。整答审核必需输入 24,503 字节，当前预算允许 22,738 字节，审核未发出，发布门槛保留结论。 [第二次实测](deep-research-evidence/openai-luna-terra-d2-second-20261127.json)
- 回放定位到原文定位器只对单条表格行保留页码，整段已解析的表格会走普通 PDF 正文匹配。新任务对同一论文及已验证表格来源中的完整行保留物理页码。复测回执重放认定第 6 页，原引文及历史回执保持一致。78 项定向测试通过，整答审核容量仍待修复。 [表格页码回放](deep-research-evidence/openai-luna-terra-d2-second-20261127.json)
- 新版整答审核共用重复的原文句段。对含单项机制解释的短审核清单，只有常规额度无法装入请求时才使用较小的输出预算。原回执回放的必需输入从 24,503 降至 23,593 字节，还原后全部检查、主张和 14 条必要证据逐项一致。生产图组装了 23,700 字节的请求，保留 15 条证据，分配 2,538 输出 Token。模拟截断被拒，126 项定向测试通过。真实审核未发出。 [整答预算回放](deep-research-evidence/openai-luna-terra-d2-second-20261127.json)
- 已通过逐项核验的跨论文证据边界在渲染成正文后会移出结构字段，旧缺项检查因此误报联合结论缺失。终审现在按同一主张和精确正文从持久审核记录恢复边界类型，文本改变或未通过逐项核验时继续报缺。复测回执重放移除了这项误报，整答请求逐字一致，模拟截断仍不发布。207 项定向测试通过，零模型调用。 [联合结论回放](deep-research-evidence/openai-luna-terra-d2-second-20261127.json)
- 表格页码、审核输入和跨论文边界修复通过全量回归后，单次真实 D2 用时约 153 秒，15 次模型调用、76,084 Token。运行中已按原始 PDF 确认表 1 第 6 页，7 条草稿主张的 9 个证据引用全部可核。事实审核在使用 10 次普通及 5 次预留调用后停下，4 条草稿主张未解决，没有进入整答审核，未发布结论。后续先回放初审停止及终审准入。 [第三次实测](deep-research-evidence/openai-luna-terra-d2-third-20261127.json)
- 第三次 D2 离线回放保留了已核验的 7 条主张。新版在逐条核验停止后尝试整答审核，请求为 19,093 字节、输出上限 3,500 Token，按现行保守计量需预留 23,617 Token，落在该次剩余的 23,916 Token 内。截断响应被拒绝。恢复时沿用原请求预算，已保存的审核结果直接复用。166 项相关测试通过，本轮无付费调用。
- 复查同次实测的两条无效审核说明。绑定原文中的 `Mip-NeRF360` 可支持说明中的同名标签 `Mip-NeRF 360`，不支持同句另写的 360 张或 360%。原始响应回放中，画质比较通过数值绑定；两段各 5,000 次迭代的说明因自行加入未绑定的“两项”仍被拒绝。审核提示已要求直述步骤，措辞效果待实测。机制描述中额外加入的视角相关颜色解释仍需引用，联合结论仍欠逐条核验。
- 联合结论的 4 条观察共享证据包。新版使用完整输入预检将它们从 4 次独立请求合并为 2 次，再单独审核证据能否支持跨论文结论。保存输入构造的三个新版请求分别为 23,080、22,394 和 21,657 字节。回放复用了前三条实测观察响应，第四条和推广判断使用模拟响应，因此结论未获批准。123 项定向回归通过。
- 第四次单例实测用时 225 秒、14 次调用、64,544 Token。9 条草稿主张通过核验，19 处引用全部匹配原文页或页面表格。联合生成给出了测量后选型建议和一个基准示例，缺少完整的跨论文边界结论，因而这次未触发新增的观察合批。整答审核还需至少 25,387 字节，超出该版本的 24,000 字节单请求窗口。最终未发布科学结论。 [第四次实测](deep-research-evidence/openai-luna-terra-d2-fourth-20261127.json)
- 对新比较任务，24,000 字节常规窗口无法容纳完整证据时才尝试扩展窗口，总 Token、调用数和时限继续由账本控制。使用第四次保存的 9 条主张和剩余预算回放，生产节点构造了 25,889 字节、输出上限 4,592 Token 的审核请求，截断的模拟响应被拒绝。169 项定向测试通过，未再发起真实调用。
- 第四次原规划把可比范围、FPS 排名限制和显存建议合入同一义务，旧分配按建议单独生成，未向模型提供前两项的联合目标。新版把可独立归类的原条件完整分配给两个目标，混在同一条件内无法分开的内容保留为联合目标。原始输入回放恢复了两篇论文约束，保留全部必要证据，联合请求 23,889 字节，两个单论文请求逐字一致。144 项定向测试通过。
- 复用第四次的两个单论文生成响应，只调用 Terra 一次验证新版联合生成，实耗 7,449 Token。三个目标均返回并编译。新增的 FPS 边界指出两篇论文都涉及 A6000，但现有引文不足以确认直接排名所需的完整条件，并把同口径基准示例与选型建议留在各自目标内。边界的三处引文逐字匹配 PDF 页。此验证止于草稿生成与引用定位，尚未执行独立语义审核和整答审核。 [联合生成验证](deep-research-evidence/openai-d2-joint-generation-probe-20261127.json)
- 对同份冻结稿进行隔离复验。沿用 7 条已有核验，另 4 条进入本次独立核验。Terra 共 7 次调用、39,499 Token，包括 1 次整答审核和 2 次有界修订生成。11 条主张全部通过语义核验，整答一致性通过，各计划子项获判覆盖，整题仍有一个未定位的完整性缺口。隔离库发布状态为部分完成，本次未改动现有任务。 [联合核验记录](deep-research-evidence/openai-d2-joint-verification-probe-20261127.json)
- 新版整答审核可为整题缺口附一段原始问题中的精确短语。它只用于定位修订，不改变通过条件，无法定位时继续保留全量缺口。对保存的真实审核响应做模拟补标，缺口由 172 字缩到 16 字，11 条已核验主张与部分完成状态均保留。117 项定向测试通过，修复后未追加模型调用。
- 冻结上一份已核验报告，只执行一次新版整答审核，Terra 实耗 8,589 Token。一致性通过，仍部分完成。审核定位到原问题「向初学者比较原始表示与压缩后部署的取舍」，其余子项结果保留。 [真实整答审核](deep-research-evidence/openai-d2-localized-audit-probe-20261127.json)
- 新的初学者比较先解释原表同组、同口径对照里的帧率、体积和画质指标变化，再列跨论文比较的边界。只有可比单位、两行共同指标和重训基线表注均得到绑定时才生成这段话。回放复用原生成响应，所有表格数值、引用和适用条件保持一致；新增说明通过本地事实预检，仍需独立语义审核。194 项定向测试通过，未追加模型调用。
- 复用 10 条已有核验，实际审核新版开头和整答，共 2 次 Terra 调用、13,783 Token。开头通过语义审核，整答一致性通过；仍判定缺少面向初学者的取舍解释。新版用该原话定位修订，回放时把修订目标从 11 条收敛为开头 1 条，其余 10 条保持已核验。实际修订输入 21,604 字节，99 项定向测试通过。 [初学者开头核验](deep-research-evidence/openai-d2-beginner-intro-probe-20261127.json)
- 局部修订实测只调用 Terra 一次，使用 7,225 Token。候选在开头另外重写了表格、设定和选型建议，因数值事实预检失败被拒，已核验报告保持部分完成。新版局部修订提示只请求改写给初学者的解释，沿用表格单元格和表注。完整请求离线预检为 22,115 字节，179 项定向测试通过，收紧提示后未追加真实调用。 [局部修订实测](deep-research-evidence/openai-d2-beginner-repair-probe-20261127.json)
- 收紧后的局部修订执行 3 次 Terra 调用、20,680 Token。开头改写通过独立核验，绑定的原表数值、条件和引文与原稿一致；其余 10 条保留。整答一致性通过，整题仍判部分完成。逐项审阅另发现速度行用「接近翻倍」报告了不同数据集的额外倍数，违反只用一组数字举例。新版在数值示例外识别语言中的帧率倍数和百分比，保留有条件的定性比较。用真实成稿回放只识别并拒绝该速度行，其余主张仍通过这项规则。相关回归 184 项通过，补充英语表达后专项 19 项通过，未再次调用模型。 [收紧后修订](deep-research-evidence/openai-d2-beginner-prose-repair-probe-20261127.json)
- 单项对照仅把速度倍数缩小为有实验设置的定性描述，核验和整答共 2 次 Terra 调用、11,194 Token。11 条主张均通过，20 处引文匹配原始 PDF，整答仍是同一个初学者缺口。再用 1 次 Terra 调用、8,548 Token 取得审核诊断，报告尚未解释画质指标及数值方向。诊断只保存在验收记录中，不改变发布条件或自动触发修订。 [单项对照](deep-research-evidence/openai-d2-single-example-probe-20261127.json) · [审核诊断](deep-research-evidence/openai-d2-detailed-audit-probe-20261127.json)
- 新版从已核对的原 PDF 表头保留指标箭头，给初学者说明这些指标的名称和方向。用 LightGaussian 第 6 页重建原表、标记基线和表注，绑定仍是两个方法在同一数据组的 10 个精确单元格。旧配置重放保留原表键。267 项定向测试通过，新解释尚未发起付费审核。
- 指标解释在隔离链路中通过真实语义核验和整答审核，报告状态为 `complete`，一致性审核通过且无剩余缺口。两次 Terra 调用共 14,316 Token，只核验改动的基准示例和整答，复用另外 10 条已有核验。11 条主张、21 处引文及同组 10 个表格单元格均核对，隔离库发布成功。精确绑定要求保留原表箭头，公开正文可使用裸指标名；使用相反箭头的对照被拒。101 项相关测试通过。本证据覆盖冻结稿的组合复验和隔离发布，未重跑全部取证及生成，未计入独立留出集或部署验收。 [指标解释复验](deep-research-evidence/openai-d2-verified-metric-probe-20261127.json)

### 2026-11-27 双论文全流程复测

候选 `ff77a79a0` 的 10,149 项离线用例全部通过。原始 3DGS v1 与 LightGaussian v6 仅提交一次，隔离运行 152 秒，无联网检索或现用数据写入。Luna 5 次共 12,862 Token，Terra 11 次共 65,998 Token，合计 78,860 Token，其中输入 72,410 Token。账单扣款金额未知。 [全量回归](deep-research-evidence/directional-metrics-native-full-20261127.json) · [单次实测](deep-research-evidence/openai-luna-terra-d2-fifth-20261127.json)

实测保存了部分报告，五条发布主张涉及的十处引文均能在指定版本的 PDF 中找到。报告保留了原始 3DGS 表示、存储与显存的区别，以及 LightGaussian 在 Mip-NeRF 360 上的速度观察。压缩机制与额外处理成本未完整核实，报告缺少同表数值示例、跨论文帧率可比性和显存受限时的选择建议。整答审核已执行，后续修订的发布审核请求需要 23,582 字节，超过当时的 16,616 字节上限。既有隔离核验曾在复用十条已核实主张后发布完整结果，当前这次从头运行的验收结果仍为部分通过。 [既有隔离核验](deep-research-evidence/openai-d2-verified-metric-probe-20261127.json)

用保存的调用账本还原修订入口，当时已用 56,368 Token。新版在一个已有初审且仍有缺口的双论文比较中，用完整草稿估算下一次终审，再从可用于修订的额度中预留这部分预算。用同一输入重放，预留量为 28,877 Token；首个修订批从四条缩至一条，输入从 23,914 降至 9,622 字节。两次回放在发送前停止。这个结果验证预算分配，尚未验证新版修订后的质量、终审能否通过或整轮费用。 [离线重放](deep-research-evidence/comparison-repair-release-headroom-20261127.json)

复用 D2 的 11 条已核验主张和原始整答审核回复，在隔离账本中重现「审核已经结算，验证节点尚未保存结果」的中断。旧版恢复时按结算后的余额组装，误报预算用尽。新版记录首次准入时的预算及审核输入身份，恢复后得到同一份 29,407 字节请求和同一输出额度，账本复用原回执，恢复出原有一致性和覆盖结论。隔离账本始终只有一笔结算，本轮没有新增真实调用或科学验收结论。 [审核中断恢复回放](deep-research-evidence/d2-answer-audit-interrupted-settlement-replay-20261128.json)

从第五次实测回溯发现，「说明两篇论文的 FPS 排名为何不能直接比较」被规划在单篇指标义务中。新版在检索前将这条已有判据分配给绑定两篇论文的联合义务，单篇指标判据与材料范围保持。用真实取证重放生产综合，联合请求增加 FPS 可比性目标，继续保留数值示例和显存建议，共 23,996 字节，冻结证据包均保留。保存的取证仍缺 LightGaussian 第 6 页关于同平台重训和星号含义的原文，数值示例可选配对数仍为零。此次未重新检索、调用模型或发布报告。 [联合目标回放](deep-research-evidence/d2-joint-speed-criterion-replay-20261127.json)

用已核对文件哈希的 LightGaussian v6 回放本地 PDF 取证。新版将同一论文、版本和页码的重训表注放入原有三个读取槽，并保留原表和已定位条件。生产原文提取保存了一条第 6 页表注，综合节点从原来的零个配对恢复到 16 个可选配对，其中两组包含带星号基线与作者方法的完整十个单元格，各同时引用原表和表注。三个联合目标及全部冻结证据包保留，请求为 23,827 字节。189 项离线回归通过。此次未调用模型，配对进入请求之后的选择、表达和最终报告仍待验收。 [PDF 表注回放](deep-research-evidence/d2-pdf-protocol-note-replay-20261127.json)

用同一保存材料单次实测联合生成。Terra 调用一次，消耗 7,330 Token。三个联合目标均返回并通过编译。模型只选了一组 Mip-NeRF 360 同表对照，服务端绑定带星号重训基线及作者方法的十个单元格，并附上第 6 页原表和表注。逐格按原版 PDF 核对一致。跨论文帧率边界与先测峰值显存再选型的建议分别生成。本次未重跑单篇稿，也未发起事实与整答核验，以上结果仅作为未核验草稿。 [联合生成实测](deep-research-evidence/d2-joint-with-pdf-note-real-20261127.json)

### 2026-11-28 双论文全流程实测与数字预检修复

候选 `349ae41ec` 沿用冻结题、原始 3DGS v1 和 LightGaussian v6。隔离运行只提交一次，用时 171 秒，共 15 次调用、75,302 Token。Luna 6 次、20,232 Token，Terra 9 次、55,070 Token。相比前一次同题全流程，少 1 次调用和 3,558 Token，多用时 19 秒。无联网检索或现用数据写入。账单扣款金额未知。 [实测记录](deep-research-evidence/openai-d2-current-candidate-real-20261128.json)

报告发布为部分完成。五条发布主张的 14 处文本引文匹配原始 PDF。数值示例只用 LightGaussian v6 第 6 页表 1 的 Mip-NeRF 360 组，对照同平台重训的 3D-GS 与作者方法，10 个单元格逐一匹配原表。报告保留了画质指标的方向和先测峰值显存的建议。LightGaussian 压缩机制、原始 3DGS 处理成本、跨论文帧率为何不能直接排名，以及基于论文取舍的显存受限选型建议仍有缺口。初审完成，后续修订的输入额度为零，未发送修订请求。

数字预检曾拒绝草稿中的三条有原文对应的陈述。新版识别已引用的 `Mip-NeRF360` 与 `Mip-NeRF 360` 是同一名称，区分数据集名和实际测量值，并识别原文的 “both configurations” 和 “three datasets”。用保存的原始草稿离线回放，三条都能进入独立语义核验。错误数值仍被拒绝，原报告状态保持为部分完成。比较、数值和相关生命周期回归 897 项通过，本次修复未新增付费调用。 [原稿回放](deep-research-evidence/openai-d2-current-candidate-real-20261128.json)

以实测账本离线重放修订入口，剩余总额度为 24,698 Token，十条草稿的发布审核预估需要预留 31,482 Token，所以当前策略未发送修订。取消该项预留的诊断对照可以组装首个修订请求，输入 19,555 字节，预留输出 4,096 Token，在发送前停止。它仍未证明后续独立复核和整答审核能纳入同一预算。 [修订准入回放](deep-research-evidence/openai-d2-current-candidate-real-20261128.json)

新版整答审核复用同一论文的重复原文片段，包括段首、段尾和被较长片段完整包含的引文。用同一份 D2 草稿离线回放，解码后的答案、8 项检查、20 条证据、原文前后段与绑定权限逐项一致。最小终审输入从 27,833 字节减至 26,552 字节，终审预留从 31,482 降至 30,201 Token。实测账本只剩 24,698 Token，仍无法准入修订。本轮没有调用模型或复核发布。 [重复原文回放](deep-research-evidence/d2-audit-evidence-overlap-replay-20261128.json)

调用账本显示，这轮 D2 的首份规划已列出四项要求，但把三项放进同一个任务项，触发了一次实际消耗 4,320 Token 的格式修正。新版在没有依赖关系、能够在四个任务项内完整分组时，用首份输出在本地拆分，之后仍校验全部原始要求、完成判据和材料范围。回放新版只使用首份回复，最终计划保留了相同的判据 ID 和材料范围。旧版回放必须再读一次修正回复。回放没有发起模型请求，也未重跑取证或发布。 [规划分组回放](deep-research-evidence/d2-plan-regrouping-replay-20261128.json)

同一轮还有三次联合取证就绪检查，共消耗 12,246 Token，六项返回判定均未就绪。根据候选哈希恢复首轮的 54 条原文，旧版请求逐字节复现。帧率判据没有收到当时已在候选集里的评测设置。新版给这个判据优先分配原始 3DGS v1 第 8 页、LightGaussian v6 第 6 和第 7 页的设置及重训表注，三段都在原 PDF 核对。机制和处理成本判据的原有引用逐条保留，首轮还装入显存受限选型判据。新版四项的输入为 19,095 字节，同一组内容若逐项发送原文为 20,773 字节，解码内容完全一致。回放停在发送前，未产生就绪结论或科学验收结果。 [历史调用账本摘要](deep-research-evidence/d2-plan-regrouping-replay-20261128.json) · [首轮取证回放](deep-research-evidence/d2-speed-protocol-readiness-replay-20261128.json)

双论文机制查询的三条本地检索结果现在能保留 LightGaussian v6 第 5 页的实际量化操作，用同一原文校验了对低重要性球谐特征进行码本匹配的描述。用生产提取和综合节点回放，该原文成为 LightGaussian 压缩机制单元格的必需证据。原始 3DGS 的处理成本单元格仍能引用训练耗时及部署资源，写稿指令要求区分初始训练、渲染开销和额外压缩，并把未知范围限于当前引文。三个综合请求均低于 24,000 字节，联合阶段保留 16 个数值配对。317 项相关离线回归通过，本次回放停在发送前，未生成新报告。 [压缩机制与处理成本回放](deep-research-evidence/d2-compression-operation-replay-20261128.json)

候选 `1e51a79c3` 用同一冻结问题单次真实复测。Luna 5 次、18,153 Token，Terra 10 次、60,561 Token，合计 15 次、78,714 Token，用时 154 秒。较上一轮同题多 3,412 Token，少用时 17 秒。无联网检索或现用数据写入。规划在本地重分组，没有发出格式修正。首稿填齐八个单元格，其中四格通过并发布。原始 3DGS 处理成本进入成稿，LightGaussian 处理成本未通过原文核验。16 处文本引用和匹配组的 10 个表格数据经指定 PDF 核对。结论保留单一数值对照和先测峰值显存的建议，机制、帧率可比性和基于论文的条件选型仍有缺口。帧率判据曾返回一次取证就绪，成稿却在数据集归属表达上未通过事实核验。初审结算 71,400 Token 后剩余 28,600 Token。离线重放显示，终审预留 25,782 Token，余量 2,818 Token，低于单个修订批次的最小输出预留。修订未发送，随后的整答审核保留了已验证的部分报告。 [单次真实复测](deep-research-evidence/openai-d2-bound-mechanism-real-20261128.json)

新版识别真实规划中的「压缩或优化操作」。用原始查询在两版间离线回放，三个检索位置内重新纳入第 5 页码本匹配原文，经提取后进入 LightGaussian 压缩机制单元格。处理成本指令改用「引用不足以量化」，保留针对论文整篇缺失断言的核验规则。综合请求分别为 23,983、23,998 和 24,000 字节，16 个数值配对仍可选择。此次停在发送前。 [真实复测与后续回放](deep-research-evidence/openai-d2-bound-mechanism-real-20261128.json)

在同一保存草稿上重放普通事实核验，旧版六个核验请求的摘要均与真实账本一致。新版初审每批最多四条，仍先按完整请求测容量。八条普通事实从 3/3/2 改为 4/4 两批，逐条还原后的正文、条件、引用关系和可绑定原文字段保持一致。显存建议及两次独立帧率边界核验的请求身份保持一致。将八条真实旧回复的证据别名按新批次重新绑定后，接受结果、拒绝结果及诊断逐条一致。两版普通事实审核请求总量从 67,417 字节降至 51,587 字节，累计预留量从 82,489 降至 61,635 Token。该预留量是各次调用预估的总和，不能替代实际结算或证明最后一个请求可用的剩余额度。新分批未调用模型，终审结果尚待验证。 [事实分批回放](deep-research-evidence/d2-comparison-four-target-review-replay-20261128.json)

随后对候选 `21f309e4d` 单次执行同一冻结案例。八条普通事实实际按 4/4 审核，全轮仍为 15 次调用，其中普通池 10 次、终结池 5 次。Luna 用了 18,267 Token，Terra 用了 60,274 Token，合计 78,541 Token、144 秒。较上一轮少 173 Token 和 10 秒。隔离成稿通过 8 格中的 6 格，补齐 LightGaussian 的机制、处理成本和速度，并保留跨论文 FPS 可比边界。核对 22 处逐字引用及同表基线对照的 10 个单元格。原始 3DGS 两条事实因把不透明度写成透明度、遗漏 A6000 评测条件的例外而被退回。初审后有 21,459 Token 可用，离线重放为修订后整答预留 30,036 Token，修订未发送。整答仅达到 `partial`。74 项定向回归通过。 [真实复测与修订预算重放](deep-research-evidence/openai-d2-batched-review-real-20261128.json)

新建双论文比较在单篇写作阶段保留技术术语原义和影响结论的评测例外。用本次真实运行离线重建，旧配置逐字复现已发送请求，新配置仍包含原始 3DGS 不透明度及 A6000 例外的原句，以及 LightGaussian 的 K-means 码本段落。逐目标证据和表格权限一致，联合请求逐字相同。241 项定向回归通过，含配置冻结、版本恢复和独立核验链路。此次截停在发送前，新规则的生成效果及 D2 科学验收仍待验证。 [真实输入离线重放](deep-research-evidence/d2-paper-wording-replay-20261128.json)

使用候选 `6ce111e63` 只重跑原始 3DGS 的单篇写作阶段。Terra 调用一次，消耗 6,813 Token、用时 9 秒，未重试。新草稿将 `opacity` 写为「不透明度」，保留 A6000 评测对 Mip-NeRF360 方法的例外，并把速度方向限定在论文图示的对照场景。两条草稿通过来源绑定及事实硬检查，逐字核对了第 1、2、8、11 页的五处引用。LightGaussian 和联合比较只复用了已记录的生成响应。本次未执行独立语义核验、整答审核或工作区发布，D2 仍按上一轮登记为部分通过。 [单篇真实生成与原文核对](deep-research-evidence/openai-d2-p1-wording-real-20261128.json)

随后用 `f79397b97` 从头提交同一冻结案例一次。Luna 5 次、17,635 Token，Terra 10 次、56,145 Token，合计 73,780 Token、151 秒。相比上次完整运行少 4,761 Token，表格通过数从 6/8 降至 5/8，结果仍为 `partial`。同表对照的 10 个数据和 17 处文本引用经 PDF 复核。显存建议补齐了画质、速度与额外处理成本的取舍。两篇机制都因球谐系数的视角外观解释缺乏所引原文被退回。原始 3DGS 第 4 页定义此前已逐字提取且归属于机制义务，本轮没有进入任何写作请求。原始 3DGS 单篇速度还加入了未与具体结果绑定的同硬件条件，联合可比性结论遗漏数据集范围限制，两条均被退回。整答审核完成，修订受剩余额度限制未发送。 [完整真实复测与证据分配核对](deep-research-evidence/openai-d2-paper-wording-full-real-20261128.json)

复查原始片段的精确终点发现，第 4 页进入证据库的是被检索窗口截断的定义前半句。新版在匹配原始表示问题时，从归属和哈希已核验的 PDF 中选出完整定义句，保留页码和原文偏移量，再按论文分配给机制写作。以同两篇真实 PDF 重放检索、原文提取和生成请求构造，两篇第 4 页定义均通过逐字提取。两个写作请求各用一个可选位置保留定义，必要证据全数保留，输入为 23,916 和 23,994 字节。联合请求逐字相同。此次离线截停在发送前。 [两篇实际原文的完整定义重放](deep-research-evidence/d2-representation-definition-replay-20261128.json)

新版速度写作将原文报告的速度对照与独立报告的硬件条件分开。只有原文将同一硬件绑定到具体对照时才可合并陈述。联合比较中的数据集字段显示为「所引段落列及的数据集」，原数据集值、硬件例外、来源绑定和待核对的 FPS 比较限制均保留。用上次原始模型响应和两篇新补齐的定义离线重放，三个阶段证据选择相同，同表候选相同，输入保持在各自上限内。此次未调用模型或重新发出事实核验。 [速度比较范围重放](deep-research-evidence/d2-speed-boundary-scope-replay-20261128.json)

候选 `291ac951e` 对原冻结题真实提交一次。14 次调用消耗 69,876 Token、155 秒，未加入外部来源或自动重试。两篇第 4 页定义均进入该论文写作请求并被通过核验的机制论断引用。两篇机制及跨论文速度边界通过逐项审核，共保留 10 条可进入整答审核的主张，其中七格有通过事实核验的内容。原始 3DGS 速度格的「两个训练结果」触发来源数字硬检查。整答审核请求需 28,586 字节，超过当轮 27,900 字节额度，未发出。运行产出 `inconclusive`，未发布科学结论。 [真实复测记录](deep-research-evidence/openai-d2-source-scopes-real-20261128.json)

整答审查输入已经携带每条主张的引用关系。新版在全部引用均有可见的已核验原文时复用这些关系，并合并两处重复的审核说明。混合来源仍保留精确的可显示引文列表。使用同轮 69,876 Token 的账本和 10 条已独立核验的主张重放，整答请求可在原上限下构造为 27,878 字节，预留 1,222 个输出 Token，截停在供应商调用前。此证据验证审核入口，整答裁决和缺失的速度格仍待验收。 [整答输入容量回放](deep-research-evidence/d2-full-answer-citation-fit-replay-20261128.json)

候选 `6264a4ea1` 复用原账本的 10 条已核查主张，发送一次整答审核。隔离账本实际预留 30,124 Token，模型正常结束并返回 606 个输出 Token，实际增量 8,840 Token，累计 78,716 Token。覆盖和一致性均完成，确认无合并冲突，原始 3DGS 速度格及相应整答覆盖仍为部分完成。Python 隔离库保存 10 条主张和一条待投递记录。复查两份 PDF 的 29 处逐字引用和一组对照的 10 个表格数据。 [一次真实整答审核及原文核对](deep-research-evidence/openai-d2-final-audit-only-real-20261128.json)

将同一份真实部分成果送入隔离 Java/Python 工作区。重复投递没有新增记录，机器版和可编辑版逐字一致，重启 Java 后可找回同一成果。两篇材料的第 4 页引用位置保留，材料文件经前端使用的工作区 API 取回且 PDF 哈希一致，跨任务访问返回 404。以测试替身建立材料处理状态，使用真实 HTTP 路由、数据库与成果投递，未写入现用服务或调用模型。 [工作区交付回执](deep-research-evidence/d2-final-audit-workspace-delivery-20261128.json)

如果用户只要求一组数字示例，单篇速度格以原文支持的方向和实际场景为主，省略额外的 FPS 数值、范围及图示视图或运行数量。方法设置与处理成本仍可保留对应的原文数值。实际记录重放中，旧稿「两个训练结果」仍被数值检查拦截，人工构造的无计数同图对照通过相同硬检查。新版保持单篇请求字节、证据权限及联合请求不变。此次未发送模型请求。 [速度定性范围回放](deep-research-evidence/d2-qualitative-speed-count-replay-20261128.json)

候选 `6a881db0b` 仅重跑原始 3DGS 的单篇写作，消耗 6,760 Token、用时 10 秒。四条分栏草稿通过来源与硬检查。速度格保留同图方向和独立的 A6000 例外，未加入运行计数。核对第 1 页图中各方法帧率的方向和第 8 页评测原文。其余两个阶段复用本地响应。本次未重新执行独立语义核验或整答审核。 [单篇真实速度复测](deep-research-evidence/openai-d2-qualitative-speed-real-20261128.json)

随后仅为该速度条目调用一次 Terra 独立核验，使用 3,094 Token。审核器报告支持，同时在解释中增加了两个原文未明确绑定的计数，应用拒收该响应。新版比较允许支持判定直接提交必要的结构化证据前提。离线保留实际审核的判定和证据路径，仅将说明替换为新版允许的空片段，速度条目通过。实际响应在两个协议版本下均被拒收。外来引文、空证据前提和无说明的否定判定也均被拦截。244 项定向回归通过。合并十一条的整答审核离线预检需要 30,371 字节，当前余量允许 18,046 字节，预检未发出请求。新版的真实核验与完整报告验收仍待完成。 [真实核验回执与离线回放](deep-research-evidence/openai-d2-qualitative-speed-semantic-20261128.json)

拆解这份审核预检，固定的题目、目标、表格、主张与校验说明占 12,447 字节，其余主要来自 23 条必需引文及其上下文。使用 OpenAI 官方 `/v1/responses/input_tokens` 对这份完整输入做一次只计数的验证，Terra 返回 8,923 个输入 Token。原运行累计 79,730 Token，预算 100,000。按 3,500 个输出 Token 预留计算，仍余 7,847 Token。该计数针对 Responses JSON 模式的确切请求，应用现行整答审核仍使用字节预留。计数未发起生成，没有改变运行账本，速度条目仍使用离线模拟判定。 [计数回执](deep-research-evidence/d2-whole-audit-count-only-20261128.json) · [官方计数接口](https://developers.openai.com/api/reference/resources/responses/subresources/input_tokens/methods/count)

候选 `a0df7810b` 已接入整答计数预检。新版 OpenAI 比较在保守字节预留无法容纳整答时，对同一份保留全部引文的 Responses 输入计数，通过数据库预算检查后才发起生成。614 项相关测试通过。完整回执离线回放保留 11 条结论和 23 条引文，准确复现计数指纹。响应缺失、超预算、材料权限丢失都无法触发生成，重复读取已完成审核复用原回执。

隔离环境使用同一双论文案例做了两次生成及一次输入计数。真实速度核验通过，用量 3,085 Token。整答审核实际输入与预检均为 8,923 Token，输出 850 Token，账本累计 92,588 Token 和 18 次生成，达到原有调用次数上限。11 条主张通过，五项计划义务通过，整答一致性通过。整答覆盖仍为部分完成，审阅器定位到「向初学者比较原始表示与压缩后部署的取舍」。当前首段从同口径例表的帧率、体积和画质指标开始，缺少面向新手的概括。这一结果保存在隔离账本，未发布到工作区，并保留了完整的真实审核回执。 [真实核验、整答审核与模拟回放](deep-research-evidence/d2-counted-audit-final-gates-real-20261128.json)

新版新手比较从已经绑定的同组表格测量生成开头，先用日常语言描述模型体积、每秒渲染帧数和画质取舍，再给出原表指标。按原表箭头区分质量指标变好或变差，缺少箭头时保留指标本身的数值方向。用同一案例的三份真实草稿响应重建报告，模型端请求保持字节一致，只有结论开头变化。其余十条主张、两条引用、十个表格单元格及测试范围逐项一致。新开头已通过事实预检，仍须独立语义核验和整答审核。704 项定向测试通过，没有新增模型调用。 [编译与来源绑定回放](deep-research-evidence/d2-beginner-tradeoff-compile-replay-20261128.json)

将新版开头加入最近一次语义审核已接受的十条主张，隔离运行未能为这条开头预留 23,132 Token，当时只剩 20,270 Token，故未发送新开头的语义核验。一轮真实终审消耗 9,257 Token，并保存十条主张组成的部分报告。新版只为单独核验新手开头的直答请求使用 1,024 Token 输出上限，原输入与审核字段不变，预计预留 20,156 Token。完整输出、来源和终审门槛继续执行。 [部分报告与预算回放](deep-research-evidence/d2-beginner-review-budget-real-20261128.json)

候选 `c9ec1472f` 的真实单条核验按 20,156 Token 成功预留，新手开头获通过，其余十条已核验主张逐字段保持一致。整答审核一致性通过，但仍有一项未覆盖，即面向初学者的部署取舍。隔离库保存部分成果。两次调用增加 15,105 Token，分支累计 94,835 Token，前一复测分支另计。新版在原有显存实测建议前明确磁盘空间、渲染流畅度和画质的不同选择条件，保留建议类型、原引用及实测后再选择的要求。原三份生成请求逐字不变，可直接复用；更新建议仅做了离线编译。 [真实语义与整答核验](deep-research-evidence/d2-bounded-beginner-review-real-20261128.json) · [部署建议回放](deep-research-evidence/d2-beginner-deployment-render-20261128.json)

从上次终审前的预算位置回放，新建议会进入独立语义核验，其他十条主张可沿用。该位置仅剩一次模型调用，无法同时完成新建议核验和整答终审。本次回放无模型调用，既有部分成果保持原样。

新版部署建议的独立语义核验消耗 2,597 Token，十一条主张都有通过回执。隔离整答终审另用一次 Terra 调用，消耗 9,760 Token。终审确认答复一致、条件建议已覆盖，指出机制对比需要用初学者能理解的话解释伪视角蒸馏等操作，隔离库保存部分报告。新运行已要求机制条目在表格内解释关键操作及其原文依据，保留既有运行的请求身份。 [建议核验](deep-research-evidence/d2-deployment-advice-semantic-real-20261128.json) · [隔离整答终审](deep-research-evidence/d2-deployment-final-independent-real-20261128.json)

按标准预算回放同一条调用链时，原论文速度段的补生成在已用 67,294 Token 时需要预留 41,403 Token，合计 108,697 Token。该补生成此前在另一个隔离账本实际消耗 6,760 Token。标准预算内的完整运行仍待验证。 [预算回放](deep-research-evidence/d2-advice-single-ledger-budget-replay-20261128.json)

新手机制修复通过 1,482 项离线检查。用同一对论文的已保存证据回放生产组包逻辑，三阶段目标与必需证据组全部保留，联合阶段请求逐字不变，两条单篇请求各换出一条可选引文。LightGaussian 请求仍含伪视角与降阶段落，单篇请求分别为 24,000 和 23,855 字节。此次回放止于组包，未调用模型。

新 OpenAI 比较任务的直接草拟阶段最多四条目标时使用 4,000 Token 输出上限。已保存的 33 个正常阶段响应中，实际最大输出为 600 Token。原速度段补生成的输入和路由沿用，预算预留从 41,403 降至 29,019 Token。以已保存的实际用量和生产预算代码离线回放，补生成及随后的独立核验和终审均可预留，合计 18 次调用、94,739 Token。回放只验证预算容量。 [阶段预算回放](deep-research-evidence/d2-stage-reservation-bounded-replay-20261128.json)

冻结的双论文开发用例从头执行一次，在 136 秒账本时间内完成终审，实付用量为 15 次生成、79,111 Token。三个综合阶段分别预留 28,966、29,005、29,011 Token，均正常完成。联合终审一致性通过，放行十条主张，隔离库结果为部分完成。跨论文 FPS 边界的原始核验判断是“引文不足以核对分辨率及计时口径”，但诊断把“两篇论文”中的计数当成未绑定的测量值。新版只从本条可见全文确认为两篇独立论文时识别这个指代。同一已保存判断离线回放通过，夹带未经绑定的额外视角数量仍被拒绝。实际报告保持原有部分状态，新手机制条目中的伪视角工作过程仍需要科学验收。 [真实运行与核验回放](deep-research-evidence/d2-bounded-stage-native-real-20261128.json)

用冻结的 LightGaussian v6 原文回放，发现旧机制查询未选中第 5 页的蒸馏训练段落，普通分段也会把教师—学生模型和伪视角采样拆成两条。新版本在原检索槽内选中原文，并保留相邻原句组成的连续引文，确认为该机制单元的必需证据。组包保持四个单篇目标，在 24,000 字节内完成。只调用一次 Terra 验证 LightGaussian 草拟，实际消耗 7,248 Token。四个单篇单元均返回，机制单元引用该段并解释了预测像素匹配和相机位置采样。原文定位与许可范围已核对，独立语义核验和整答终审仍待完成。807 项相关离线回归通过。 [原文回放与单篇草拟](deep-research-evidence/d2-distillation-operation-packet-and-draft-20261128.json)

隔离复验保留九条内容和引文原样的核验结果，按完全一致的请求摘要重放两份跨论文 FPS 审核回执，并对新版机制做一次独立核验，再做一次整答终审。两次调用分别消耗 4,014 和 9,776 Token。十一条主张获接受，帧率比较边界和整答一致性通过。唯一剩余的整答缺口是初学者术语解释，隔离库仍保存部分报告。在标准预算下重新核算这组实际回执，17 次调用结算 91,196 Token，最高预留加已用量为 99,396 Token。这是跨运行回执的预算回放。

真实诊断回放显示，旧修订只会重写数值结论。新版把明确点名的术语匹配到已有的两个机制单元，保留其余九条已核验内容。新草拟要求在首次出现关键术语时就地用通俗中文解释。这次修订路由复验未调用模型。 [独立核验、终审与路由回放](deep-research-evidence/d2-distillation-independent-review-and-coverage-20261128.json)

首次局部修订的整段改写消耗 4,075 Token，第二个单元在发送前超出当时的证据窗口。初版术语插入验证消耗 872 Token，后续调用未进入生成。修正批次归属后，两个单元合并成一次 1,762 Token 的释义生成，独立核验和整答终审分别消耗 5,441、9,703 Token。服务端只在术语首次出现处插入释义，保留正文其余文字、条件和引用。两条修订获独立核验，整答一致性通过。隔离成果仍为部分完成，此次缺口落在额外处理成本。

已核对 LightGaussian v6 第 6 页的码本微调和第 7 页的剪枝后协同适应，各报告 5,000 次迭代或步数。新比较运行分别保留两段成本证据。离线回放在 22,870 字节的单篇综合请求中保留两段及原必需证据组。蒸馏的操作可据原文解释，现有引文无法量化其实际时间或计算成本，也不能将两阶段的迭代数合并为总成本。成本修改后的报告尚待真实验证。 [术语终审及成本取证回放](deep-research-evidence/d2-term-insertion-coverage-and-cost-replay-20261128.json)

隔离复验替换 LightGaussian 成本单元，逐字保留另外 10 条已核验论断及引文。首次整答终审需要 32,279 字节，超过旧的 32,000 字节窗口，系统在发送前保留不确定状态。新版只为支持供应商输入计数的比较终审提供 36,000 字节上限。终审实测输入为 9,355 Token，通过预留后生成，完整性与一致性均通过，发布状态为 `complete`。此次三段生成累计 21,349 Token，另使用一次输入计数接口。已回查两篇原文的引文和 LightGaussian 表 1 的行列数据。166 项定向回归通过。 [隔离复验与原文核对](deep-research-evidence/d2-processing-cost-integrated-real-20261128.json)

候选 `6e3559e31` 从头运行标准预算的 D2，16 次生成使用 81,844 Token，图运行计时 151 秒，发布 10 条已核验论断。整答一致性通过，终审仍标记跨论文帧率可比条件与显存建议缺口。模型已返回显存实测建议，旧编译器只看规划改写的英文要求，丢失原问题的「显存」限定并拒绝该建议。成本查询只保留第 7 页剪枝恢复证据，未选中第 6 页码本微调。修复后对原回执离线回放，显存建议成功编译，另外 10 条内容与引文保持一致。成本检索同时保留第 6、7 页，三路综合请求均在 24,000 字节以内。新版还要求点明帧率对照依赖的具体条件。295 项定向回归通过，修复后的真实终审尚待验证。 [从头运行与回放记录](deep-research-evidence/d2-current-standard-real-and-routing-replay-20261128.json)

候选 `b1a5dcb4f` 在隔离环境从头执行同一个 D2 标准预算案例。15 次生成使用 76,150 Token，图运行计时 132 秒。整答一致性通过，保存的部分报告收录 10 条已核验论断，包括显存受限时先实测再选择的建议，以及 LightGaussian 的剪枝恢复和码本微调成本。原文核对覆盖 29 处字面引文和同一张原表的 4 次引用。跨论文 FPS 排名边界仍被终审标为缺口，草稿将 LightGaussian 片段中的编号 `[16]` 解释成指定论文，而片段没有给出文献表或明确归属。修复 `3ef7906cd` 要求综合阶段省略未经证实的编号归属，并在离线原始回执回放中让审核正确识别引文编号，仍拒绝原草稿的无证归属和伪造的测量值。修复前 1,083 项联合回归和修复后 390 项定向回归通过。原用例的修复后完整运行和独立留出验收仍开放。 [标准预算运行和审核回放](deep-research-evidence/d2-literal-intent-standard-real-20261128.json)

修复后候选 `cea48cd04` 在相同标准预算从头运行，16 次生成、75,932 Token、135 秒，隔离保存 9 条已核验论断。跨论文 FPS 排名边界通过条目审核和整答终审，报告指出同为 A6000 也不能据已有引文确认具体场景、分辨率与计时口径对齐。显存实测建议、LightGaussian 两项处理成本及同表对照均保留。最终仍为部分报告，原始 3DGS 的额外处理成本与渲染速度各缺一个已核验条目。两条草稿分别被迭代数写法和图例配置数量拦截。修复 `bbf1009c8` 让明确的 `7K`、`30K iterations` 与全写等价，原始回执的迭代数条目通过数字预检，篡改的 31,000 和图例配置数量依然被拒绝。257 项定向回归通过，迭代数条目的语义复审及另一条的事实表达仍待验证。 [修复后运行和迭代数回放](deep-research-evidence/d2-bibliography-boundary-standard-real-20261128.json)

### 固定案例证据

D3-v20 保存的第二批审核只分配了 8 项检查，原始截断回复却返回 27 个检查 ID，其中 19 个属于别批。第一批完整回复也含以方案内部 ID 代替数组下标的无效路径。新版向审核提供事实正文的精确路径，并在下一批发出前验证上一批的方案路径、引用范围和原文绑定。用同一份保存方案生成三个请求，分别为 22,762、31,913、31,873 字节，完整方案和 27 项冻结检查均保留。仅转换旧回复的传输格式后回放，第一批因原有无效绑定停止，恢复时未重复调用，后两批未发送。本轮没有真实模型调用，科学验收仍待通过。 [请求与检查回放](deep-research-evidence/d3-indexed-review-batch-bindings-20261127.json)

候选 `19adf7cb7` 通过 294 项实验相关离线检查。随后 D3 单次隔离实测，用时 107 秒，Luna 5 次用 17,138 Token，Terra 1 次用 11,698 Token，总计 28,836 Token。生成请求为 31,792 字节，模型正常输出完整 JSON，但 5 个共享状态、2 个共享步骤、1 个共享预算带了臂级组列表，另声明了未纳入分析的存储指标。未发出科学审核。离线只在三个显式共享的输入字段中去除重复的全四组列表，8 项范围错误消失，指标缺口仍保留。实例仅提交一次，未重跑，未改动现用任务数据。 [单次实测与范围回放](deep-research-evidence/openai-d3-indexed-review-real-20261127.json)

新版允许编译器消除明确标为共享、且完整重复四组的列表，部分或未知组仍由校验拒绝。模型只声明将进入四组对照的测量项，分析列表由服务端从测量项生成。用上次模型原稿仅移除旧版冗余分析列表，保留所有测量、四组操作及未解决条件，编译通过。原文预检随即拦下三条事实。用仅改动三条事实的夹具走完修订，其他字段逐项一致，修订稿通过原文预检并进入科学审核发送前。新场景的生成组装为 31,875 字节，本轮未发出模型请求。 [生成及修订回放](deep-research-evidence/d3-derived-analysis-scope-replay-20261127.json)

以该修订稿作最终正文容量回放，科学通过使用纯内存夹具。17,140 字节的编译正文经现有审核组装后，空证据请求已达 33,106 字节，超过原 24,000 字节窗口。原型共享正文中逐字重复的状态名等字符串，并使用针对实验方案的精简审核说明。在 32,000 字节窗口内，包含全部引用证据的最小请求为 31,002 字节。解码后逐项核对，问题、正文、9 项固定检查、绑定权限和 9 条引用原文都一致。把此前真实运行、事实修订和科学审核的历史消耗叠加后，按常规输出预留仍缺 2,257 Token。短输出选项在相同假设下容纳 2,545 输出 Token，刚好用完剩余额度。所有调用均在内存拦截，模拟空回复仍返回无效审核。原型尚未接入产品，实际额度和科学结论仍待验证。 [最终审核容量原型](deep-research-evidence/d3-final-audit-capacity-prototype-20261127.json)

独立工作树接入实验专用审核请求。按同一草稿回放，完整问题、发布正文、9 项检查、绑定权限和 9 条引用上下文逐项一致。标准额度已用 63,000 Token 时可用常规输出上限 4,802 Token；已用 65,429 Token 时，保留全部引用并把多余容量给输出，请求为 30,879 字节，输出上限 2,668 Token。已用 66,000 Token 时在发送前拒绝。模拟空回答和截断回复均未获发布批准，未调用真实模型。 [接入回放](deep-research-evidence/d3-final-audit-integrated-replay-20261127.json)

全量回归在 `067e4ec0a` 的 Python 源码上结束，510 个模块共 10,153 项通过。随后合入已通过 115 项定向检查的终审提交 `8bc2aa5da`，隔离实测 D3 一次。用时 105 秒，Luna 5 次用 17,137 Token，Terra 2 次用 16,855 Token，总计 33,992 Token。四组方案通过结构校验并完成一次事实修订，修订仍因「2 个新高斯」未通过原文数字预检，科学审核和最终正文审核均未发送。原文 PDF 第 5 页在引用前文确实用英文明确给出这个数量。新版只识别以明确替换关系连到高斯的英文数量词。保存修订稿按新版回放，原有事实问题清零，科学审核请求在发送前截获。只绑定正文中不含该数量的引用字段仍被拒绝。未再发送模型。 [全量回归](deep-research-evidence/d3-derived-analysis-native-full-20261127.json) · [真实复测](deep-research-evidence/openai-d3-release-audit-real-20261127.json) · [数字绑定回放](deep-research-evidence/d3-replacement-count-replay-20261127.json)

保存修订稿把已写清取得方法、验收和停止条件的原始图像、实现环境及训练用 SfM 也重复归入 `unresolved`，会阻止完成状态。新任务的生成及涉及科学缺口的修订请求明确区分执行前提与未解决的设计决策。服务端仍保留真实未解决事项的发布门槛。以同一修订稿仅移除重复条目的夹具回放，三个资产继续明确标为待准备，准备停机条件和其余方案逐项一致。新版生成请求 31,693 字节，保留原证据。三批模拟科学答复之后组装了 31,984 字节的最终审核请求，模拟空回复仍不发布。真实生成是否按新版表达及科学验收仍待确认，本轮无新增模型调用。 [执行前提回放](deep-research-evidence/d3-conditional-prerequisites-replay-20261127.json)

候选 `1796350b8` 单次真实复测用时 104 秒，Luna 5 次用 17,084 Token，Terra 2 次用 18,586 Token，总计 35,670 Token。真实草稿列出三个待准备项，未重复归入 `unresolved`，并首次在此新版流程下直接通过数字预检、进入科学审核。首批只检查 7 条事实，审核回复完整结束。Bicycle 场景名绑定了 E3 正文，但图 5 的标签实际位于同一证据的 `before` 字段。绑定预检因此阻止了后续两批。新版在事实检查中标出支撑数字的最小已核实上下文字段，事实通过仍需独立判定。回放保留 22 项检查，旧回复继续被拒绝；仅给离线夹具追加 E3 前文绑定后，流程到达第二批发送前。无自动重跑或新增模型调用，科学和最终发布未通过真实验收。 [真实复测](deep-research-evidence/openai-d3-conditional-prerequisites-real-20261127.json) · [上下文绑定回放](deep-research-evidence/d3-review-context-hints-replay-20261127.json)

复用同一份已保存真实方案，只发送科学审核，没有重新读取或生成。Terra 仅调用一次，实际用量 7,179 Token。图 5 这次正确绑定了 E3 前文和正文，但克隆检查额外引用了该事实未声明的 E2，首批仍被拒绝。新版把每项事实自身的原文别名和正文指针写入输出结构。离线用新版检查旧回复仍拒绝，夹具只移除额外别名后进入第二批发送前。全部 22 项检查保留，计入传输结构的三批请求均不超过 32,000 字节。没有再次发送模型，也没有获得科学审核通过。 [复用方案实测与结构回放](deep-research-evidence/d3-saved-proposal-bound-facts-20261127.json)

候选 `f389df733` 复用同一份已保存方案，三批科学审核均获得完整回复，共 27,313 Token。第三批中有一项返回 11 条正文绑定，超过旧上限 8，且绑定了三组完整对比权重。新版上限设为 16，允许精确的对比权重数组路径并在本地解析到四个标量，其他数组仍拒绝。未经改写的三份真实回复按新版回放，22 项中 17 项通过、5 项未通过。主要缺口是测试相机如何在不更新场景参数的前提下配准到训练坐标系，以及 OOM 失败窗口如何计量和报告。新版科学修订请求保留完整方案、原始证据和全部未通过项及一致性问题，省略已通过项的重复反馈，回放从 35,490 字节降至 31,930 字节并到达发送前。更新后的生成请求为 31,668 字节，六项必需证据均保留。本轮未发送修订或终审，科学验收仍未通过。 [三批真实审核与修订预检](deep-research-evidence/d3-bound-facts-scientific-findings-20261127.json)

候选 `29d0e7189` 复用已核对的三份真实审核回复，只执行一次 Terra 科学修订，实际用量 11,801 Token。修订给出训练外参对齐或冻结点云位姿定位、量化验收、无效时停止，且把完整窗口的设备显存采样峰值与 OOM 失败诊断分开。四组、因素、预算、论文事实、配对、种子和训练划分逐项一致，待准备资产没有被声明为已取得。修订稿通过结构和事实预检。完整复审组装达到 34,831 字节，超过 32,000 字节上限；标准账本复用先前消耗后仍余 32,260 Token。真实复审未发送。离线用更宽窗口诊断，三批分别为 33,245、40,248、38,836 字节，显示需要重组复审输入以保留依据和全部检查。原方案及真实审核回执保持不变，未获得发布批准。 [单次科学修订与复审容量](deep-research-evidence/d3-scientific-repair-real-20261127.json)

离线拆分原型在事实批次仅发送待核论文事实，其余批次仍携带完整方案，按实际输入容量拆分对应检查。22 项全部装入，五个请求为 15,608、31,826、31,943、31,928 和 31,976 字节。该原型只证明单次容量可满足，增加调用数，未进入现用代码或付费复审。

三批复审方案已经接入。当常规组装无法容纳时，事实批次保留全部论文事实和其引用，方案和人类要求批次继续携带完整修订稿并核查整体一致性。复用真实修订稿，22 项检查和六项必需原文均保留，三批请求分别为 14,845、31,913、31,746 字节。按当前保守预留规则，第二批需要 37,033 Token，超出该已保存运行的剩余 32,260 Token。因此本轮未发送付费复审。 [三批复审回放](deep-research-evidence/d3-revised-scoped-review-capacity-20261127.json)

新版为三类分批复审分别解释输入字段、数组路径和通过条件，明确要求归因回指原文、用户要求按义务与判据 ID 对照。用同一修订稿离线回放，仍覆盖 22 项检查、保留六项必需原文及两个设计批次中的完整方案，三批分别为 14,733、31,849、31,981 字节。第二批所需保守预留仍为 36,969 Token，本次回放未调用模型。既有运行按原提示词版本核对请求身份。

独立诊断复用修订稿，只检查此前失败的五项，一次 Terra 调用消耗 9,503 Token。原回复因理由超长被拒绝。对照方案确认，锁定清单时声明测试相机已就绪，实际配准步骤未登记创建或更新该状态，测量随后读取了这个提前就绪的状态。新版审核可精确绑定步骤的读取、创建和更新字段，仍拒绝越界步骤路径。离线回放保留已核实的七项原文事实和全部 22 项检查，三个请求均在 32,000 字节内。原运行剩余预算仍不足以预留完整复审，新版尚无科学审核或发布通过。 [相机状态诊断与审核绑定回放](deep-research-evidence/d3-camera-state-diagnostic-and-review-binding-20261127.json)

新版四组方案支持评估专用的共享准备步骤。该步骤读取冻结参考，在共享时限内创建固定的评估状态，不更新既有状态；训练、克隆和配对起点不可引用其输出。用保存的 D3 修订稿制作离线修订夹具，将锁定清单、冻结训练 SfM、测试相机配准和最终测量逐项绑定到实际步骤。原来的四组、因子、预算、引用及对比权重均保留。把测试相机接回拟合或克隆、配准时改写训练参考、测量遗漏相机读取时均被拒绝。新版生成请求 31,966 字节，保留原引文，未调用模型。独立生成与科学复审仍待验收。 [评估准备状态回放](deep-research-evidence/d3-evaluation-preparation-state-replay-20261127.json)

评估准备版单次实测生成四组结构有效的草案。测试相机由独立的只读参考配准步骤创建，只有评估读取。事实修订后，球谐频带的英文数量词仍被事实预检判为无依据，修订后的完整审核请求亦超过单批容量。此次 7 次模型调用结算 34,343 Token，用时 137 秒，科学审核未发送。新版用同一份真实修订稿离线回放，严格绑定原文中的“一条频带”和迭代间隔，并将全部 25 项科学检查分入 19,361、31,934、31,998 和 31,705 字节的四批。首批预算准入通过，发送前截停，未获科学批准或发布。 [真实生成与整套复审准入回放](deep-research-evidence/d3-evaluation-preparation-live-and-review-admission-20261127.json)

复用该真实修订稿完成四批独立审核请求，新增 4 次调用、33,531 Token，原案例累计 11 次、67,874 Token。9 项来源事实全部获得通过响应，前三批通过传输与来源校验；第四批给单项检查列了 17 个路径，超过上限 16，被拒绝。审核同时指出初始化与恢复配置、共享准备计时和设备级显存采样口径仍有缺口。新版明确事实批只审论文事实，标明每项的路径上限，并要求把分配器峰值和设备采样最大值分开描述。用同一修订稿离线重建，全部 25 项检查可装入三批，分别为 19,314、31,803 和 31,989 字节。没有重发审核，也未触发整答审核或发布。 [四批审核原始结论与新版回放](deep-research-evidence/d3-evaluation-preparation-full-science-review-20261127.json)

参照真实审核反馈构造离线修订夹具，明确训练 SfM 的初值构造和检查点恢复验收，把测试清单及相机分别绑定到评估准备步骤。统一共享准备计时，保留位姿配准子时限，训练仍为各臂 10,000 优化步。设备显存指标为完整窗口内的采样最大值，目标 20 Hz、允许间隔最多 100 ms，另报分配器高水位并排除失败窗口。编译拒绝把测试清单读入拟合、把测试相机读入克隆；原文事实预检通过。25 项科学检查可装入五批，原运行剩余 32,126 Token，仍低于首个设计批次所需的 37,080 Token 保守预留。未调用模型，夹具的科学验收仍待执行。 [实验执行条件修订回放](deep-research-evidence/d3-executable-protocol-repair-replay-20261127.json)

用原始审核返回离线复核失效批次之前的三批。共 24 项记录通过返回结构、绑定和来源校验，其中 6 项指出方案缺口，另有 3 条绑定到方案字段的整体问题。第四批涉及的 1 项仍无有效结论。事实批的整体判断未通过，不能复用作事实批准。此运行已使用一次修订，历史回执和整体审核状态保留，未追加模型调用。 [审核中断回放](deep-research-evidence/d3-validated-review-prefix-replay-20261127.json)

OpenAI 科学审核的原子预留优先按字节上界。仅当上界导致 Token 准入失败时，再对同一个 Responses 请求计数并以实测值加余量预留。调用次数、各池容量及材料授权继续由原检查执行。以实际四批审核回执离线复放，保留 25 项检查、13 个引用别名和每批原请求身份。同一账本从 67,874 Token 起步时，旧预检在第一批前停止。模拟实测计数后前三批可进入审核，第四批需要将累计预留提高至 106,274 Token，超过 100,000 上限，发送前停止。计数夹具使用同一请求的历史输入 Token，未访问计数接口或生成。427 项相关回归通过，D3 科学验收保持未完成。 [四批预算回放](deep-research-evidence/d3-adaptive-counted-review-replay-20261128.json)

候选 `7a6eb2b51` 将能同批评审的一条用户要求与设计检查共享同一份方案，保存的 D3 请求由四批减为三批，总计少 32,146 字节。事实批逐字相同，两批设计审核保留完整方案、全部 25 项检查、事实引用及冻结前提，重新解码确认原文与上下文一致。379 项相关回归通过。对两个新审核请求执行 OpenAI 输入计数，分别实测 8,517 与 8,479 Token，没有发起生成。以原累计 67,874 Token 和历史事实批 5,229 Token 为基准，第二批按输出上限结算、第三批按完整预留计算，科学审核预计达到 99,315 Token。该预算推算尚未涵盖整答终审，也未产生新的科学判定。 [分批回放与实测计数](deep-research-evidence/d3-compact-scientific-review-packing-20261128.json)

最新保存的 D3 方案以科学通过的内存夹具作终审容量测量。真实编译正文及全部 11 项检查、9 条引用可逐字还原，输入为 35,267 字节。新 OpenAI 实验终审允许经过官方计数的输入使用最多 40,000 字节，普通终审仍限 32,000 字节。实测该输入为 10,098 Token，按 5,732 输出 Token 和 1,024 余量预留，终审开始前累计上限为 83,146 Token。此前 92,462 Token 场景仍需节省 9,316 Token。回放的空回复未获批准；计数接口只调用一次，未发起生成或发布。434 项相关回归通过，预算门槛调整后 73 项定向复核通过，与前者重叠。 [最终审核输入与计数回执](deep-research-evidence/d3-final-audit-counted-budget-20261128.json)

候选 `3089a7549` 单次隔离复测从新任务开始，7 次生成用 34,464 Token，完成四组草稿与一次事实修订。两条事实在修订后仍停在预检。其一是第 6 页图注中的英语分裂数量，修复后在明确的高斯先行词与同句分裂关系中识别 “in two”。其二是将拟议四组设计混入论文单因素消融事实。新版明确要求把拟议分组留在设计字段，并阻止这类事实收到只按数字匹配的替代引文。回放复用原生成响应，只在离线夹具中删去混入第二条事实的拟议说明，两条事实通过预检，保留原引文、完整方案和 23 项科学检查。522 项相关回归通过。 [真实生成及事实预检回放](deep-research-evidence/d3-counted-fresh-fact-boundary-replay-20261128.json)

候选 `0ac2134c6` 在隔离账本中复用上述事实修订夹具与此前真实用量。仅发送三批科学审核，新增 27,438 Token，累计 61,902 Token、10 次生成。六项论文事实全部通过，23 项学术检查共通过 18 项。五项失败集中在可见性与梯度统计、D-SSIM 与测试相机配准的可执行定义，以及克隆位移、分裂采样和缩放、优化器状态的论文证据边界。审核响应完整有效，仍未获得科学通过，因此未触发终审或发布。 [真实科学审核回执](deep-research-evidence/d3-fact-boundary-scientific-review-real-20261128.json)

回查该案例实际传入的 15 条生成证据，原始 3DGS v1 第 5 页关于克隆位移、分裂子体采样与缩放的完整段落未被选入。新版沿本地授权材料读取这段连续原文，并将其与既有的协方差初始化依据一起保留。用原 PDF 和原任务回放，从检索、读取、可定位提取走到生成前，原有必需证据全部保留，完整请求为 31,503 字节。新版生成说明要求区分论文操作与拟议优化器状态，并定义梯度可见性、统计分母、无观测处理、D-SSIM 与相机配准的执行和验收口径。377 项相关回归通过，未发起模型调用，执行定义和科学质量仍需真实复核。 [第 5 页原文绑定与生成输入回放](deep-research-evidence/d3-densification-passage-replay-20261128.json)

补齐原文后，复用原有 Luna 规划和阅读结果，Terra 新增四次调用，结算 31,742 Token。计入复用的 17,377 Token，完整链路累计 49,119 Token。生成草稿把克隆、分裂操作绑定到第 5 页原文；一次事实修订移除了原引文无法证明的缺失断言。事实审核七项通过，第二批设计回执引用完整的二因素水平对象，旧校验器在第二批停止。

新版对这四个固定路径逐项校验两个已声明因子的 0/1 水平。未修改的两批真实回执离线回放后，24 项预定检查中的 13 项通过引用校验。新版重新分批仍覆盖全部 24 项，五个请求均低于 32,000 字节，事实批逐字一致。离线回放无额外模型调用。剩余 11 项、整答终审和工作区发布均未验证，D3 保持未完成。 [复测用量与原始回执回放](deep-research-evidence/d3-densification-regeneration-and-group-bindings-20261128.json)

用提交 `77d20f5ce` 在隔离库复核同一份保存方案。事实批请求和原回执逐字一致，复用七项事实审核，省去一次生成。Terra 新发四批设计审核及两次预算所需的输入计数，新增 38,077 Token，累计 87,196 Token。全部五批通过回复结构和引用校验，24 项中 22 项通过。其余两项要求统一因子与训练步骤的克隆方向算法，并明确预训练到四臂的相机序列、随机状态及逐高斯可见梯度的取得方式。整份方案的一致性未通过，未发送整答终审、未发布。

新运行在生成时明确要求上述执行定义，并要求多相机梯度先逐观测映射到共同坐标系再汇总。用同一保存输入回放，原研究要求和引用原文逐字保留，请求由 31,503 增到 31,774 字节，低于 32,000 字节限制。新版提示仅做离线验证。 [真实审核及下一版输入回放](deep-research-evidence/d3-factor-level-audit-real-20261128.json)

用提交 `64169b820` 单次重新生成 D3，复用五次常规规划和取证。Terra 执行一次生成、三批科学审核，新增 36,955 Token，累计 54,332 Token。全部审核回执有效，26 项中 24 项通过。新稿已给出检查点相机游标、随机状态与逐观察梯度映射。审核仍指出克隆子体向负梯度移动与原文方向不一致、未解释省略大尺度裁剪，以及投影、渲染和可见性实现缺少足以复现的准入条件。修订请求为 34,523 字节，超出传输上限，未发送。

新版只在科学修订包超限时启用简化说明，省略仅在服务端使用的路由字段。原方案、研究要求、审核反馈和原文证据逐项核对一致，新请求为 31,965 字节。离线已走到修订调用前，尚无新版模型修订、终审或发布。 [真实生成与修订请求回放](deep-research-evidence/d3-execution-rules-scientific-real-20261128.json)

候选 `b7016ed35` 隔离执行此前未发送的修订一次，并独立复审。修订通过结构与来源校验，复用九项事实审核。三批新复审均返回有效回复，已核对的 21 项中 20 项通过，其中四组干预、克隆位移及共同裁剪通过。一项仍缺渲染、训练和可见性实现的端到端准入证据。累计使用 93,565 Token，最后五项所在的单批在预算预留阶段停止，未发送。整答终审无调用，隔离库零发布。 [真实修订与复审回执](deep-research-evidence/d3-compact-revision-real-20261128.json)

新版 OpenAI 科学复审只有在能减少批次并保留每项原有证据时，才采用最多 35,000 字节的设计批。超出原 32,000 字节的设计批须先实测输入 Token，再按原调用和 Token 预算预留。用同一修订稿回放，九项事实审核及原回执保持一致，四个设计批合成两个，累计设计请求由 127,453 降至 69,898 字节。逐项解码确认 26 项标准、原方案与每项已有的原文证据均保留。两个实际计数为 9,528 和 9,631 Token。沿用复审开始前的 65,061 Token 并按两批输出上限和最终批预留余量计算，第二批准入为 93,436 Token。整答终审仍需单独核对用量，未生成新判定。 [分批回放与实际计数](deep-research-evidence/d3-counted-scientific-window-20261128.json)

首次按合并批发起审核时，计数服务未返回有效数量，发送的生成请求为零。同一请求单独复查返回 HTTP 200 和 9,528 Token。修复将这类计数失败记录为生成未开始，并增加有界计数等待和分类日志。候选 `eca29943c` 在隔离库实测两批均先计数再完成生成，新增 21,743 Token，合并批方案自原修订后分支起点累计 86,804 Token。此前四批方案的 28,504 Token 属于另一复审路径，已消耗且另行保留。九项事实审核沿用原回执，26 项均收到有效判定，20 项通过。六项涉及资产和预检、渲染可见性实现或准备阶段预算，整答终审与发布均未执行。

新增的生成说明要求在方案中固定投影、有限支持、可见性、混合和数值验收案例，并明确先过梯度阈值再分大小。审核说明要求核对可执行的获取和停止条件，声称资产已取得或用户明确要求当前证明时继续要求实证。训练准备连续计时，隔离的评估准备可使用独立上限。离线回放保留同一生成取证，最新生成请求 31,853 字节，设计复审仍为两批。新说明尚未真实生成或重新判定。 [合并批真实回执与新版输入](deep-research-evidence/d3-counted-window-review-real-20261128.json)

用提交 `59890afe3` 隔离生成并审核一例新版 D3。复用五次常规规划和取证，新增一次生成及三批有效科学审核，实用 37,172 Token，累计 54,549 Token。新版明确了投影协方差、有限支持、深度排序混合和可手算的验收例子，26 项中 24 项通过。剩余两项要求明确区分所引原文对克隆、分裂的描述与拟议父子优化器状态。该次修订输入 32,317 字节，发送前停止。新版进一步精简科学修订说明，并要求把论文缺少细节的说法限定到所引原文。保存输入回放为 31,960 字节，原方案、研究要求、证据和审核反馈逐字保留。 [新版实测与修订回放](deep-research-evidence/d3-renderer-readiness-real-20261128.json)

用提交 `a77ac0765` 发送此前未发出的修订一次，新增 9,187 Token，累计 63,736 Token。回复的基线摘要混入了 PDF 文件哈希的后半段，修订被身份校验拒收，没有进入复审。新版响应 schema 将基线限定为当前方案的精确摘要。离线回放维持原输入数据，完整请求为 31,978 字节。仅更正摘要的夹具通过编译，但仍因两个缺少依据的否定表述被预检拒绝。将表述限定为“所引原文不足以确认”，并将内部代号只保留在引用字段后，离线夹具预检通过。两种夹具都未用于真实运行，未发起新版复审、整答终审或发布。 [归属修订与身份回放](deep-research-evidence/d3-optimizer-attribution-repair-real-20261128.json)

用提交 `c23d26703` 复测一次绑定基线摘要的修订，新增 9,255 Token，隔离分支累计 63,804 Token，前一版失败修订的用量另计。模型返回了正确的基线，原始修订通过编译。事实预检将两句“所引论文段落未说明”拦下。新版仅对具有页码、原文段落边界和逐字校验的所引全文片段识别这一限定主语。整篇论文范围的缺失断言、无定位片段及正文内的内部引用代号仍被拦截。对未修改的真实修订回执离线回放，两项预检问题清零，26 项科学要求均保留，尚待独立复审与终审。 [真实修订与引文范围回放](deep-research-evidence/d3-bound-attribution-passage-replay-20261128.json)

候选 `f37d4e5d5` 对未修改的真实修订发起科学复审，新增两次 Terra 生成，消耗 14,906 Token，分支累计 78,710 Token。事实批九项全部通过，含克隆及分裂的引文范围。第二批回复指出缺少零阶 SH 编码与基函数求值规则，同时引用不存在的 `/states/10/representation`，整批因绑定错误被拒。后两批、整答终审和发布均未执行。新版生成要求明确 SH 基函数及阶数、RGB 编码、观察方向和求值规则。审核请求提供状态 ID 的零基顺序，保留越界拒绝。离线回放的新增生成输入为 31,936 字节，四个审核请求均保留，事实批逐字一致。 [原始复审与状态索引回放](deep-research-evidence/d3-located-attribution-scientific-review-real-20261128.json)

候选 `ee9c64b01` 重新生成一次。新版确立 SH 基函数、RGB 编码及求值规则，三批科学审核的引用均有效，24 项通过 23 项。剩余一项发现共享预训练的显存记录未纳入完整训练峰值。模型修订将共享与各臂峰值组合为同口径阶段最大值，旧结构校验只接受各臂捕获，拒绝了该修订。新增五次模型调用共 47,698 Token，复用常规步骤后累计 65,075 Token。

结构校验现支持完整训练口径下绑定共享与各臂显存记录，使用该口径时每个测量步骤必须读取所有共享阶段和对应各臂的记录。原修订回执逐字复播后编译成功，漏读共享记录的对照仍会被拒。新版生成明确完整训练计量要求。离线可构建原事实批和两个设计复审请求，事实批可复用，仍需独立科学复审。 [真实审核与显存修订回放](deep-research-evidence/d3-sh-and-shared-peak-real-20261128.json)

候选 `8a27b8257` 复用七项事实审核，发出第一批设计复审，新增 10,890 Token，累计 75,965 Token。旧解码器拒绝回复中的 `sourceContext.after`，后一批未发送。新版只把两个明确的上下文字段写法映射到原字段，并允许将 `/data/seeds` 展开为冻结的无重复整数种子。使用两项规则对原回执离线重放，共享显存检查通过引用校验，训练内参来源、新高斯 ID 分配与克隆方向符号的科学问题仍保留。新版生成明确这三点，原取证输入保持一致，完整生成请求为 31,939 字节。未新增复审生成、正文终审或发布。 [共享显存首批复审及字段回放](deep-research-evidence/d3-shared-peak-review-field-real-20261128.json)

候选 `c71227189` 沿用 5 个规划与取证调用，真实生成新增 12,273 Token，用时 59.89 秒。草稿在显存指标中引用共享峰值记录，但将创建该记录的预训练步骤标为 `prepare`，结构校验拒绝该报告。另回查原始 3DGS 第 5 页，原回执中的减号没有清楚说明与论文位置梯度方向的关系。新版要求共享预训练声明为 `fit` 并单独分配预算，明确克隆位移所依据的有符号梯度。离线请求为 31,975 字节，保留原有 14 条证据。将共享准备和训练拆开的本地夹具通过结构与事实预检，可生成三个审核请求。225 项回归通过。原始回执保留结构失败状态，科学复审未发出。 [真实生成及阶段结构回放](deep-research-evidence/d3-shared-fit-stage-structure-real-20261128.json)

候选 `a16e8697b` 的真实生成通过结构核验。四批科学审核共 25 项，通过 22 项，包括全部 8 条来源事实。剩余问题涉及 SfM 点颜色初始化、测试图像如何匹配冻结内参，以及零误差下的 PSNR 与因子对比。旧修订请求为 33,240 字节。新版保留整份方案、原文引句与失败项引用的相邻上下文，并锁住已核验事实，将修订请求缩至 29,458 字节。真实修订新增 10,309 Token，结构校验通过，来源事实全部相同，累计 75,158 Token。修订后的复审原请求为 37,530 字节，未发送。离线回放可沿用 18,136 字节事实批，将其余检查分为 33,596、34,314 字节两批，在实际计数与预算预留通过后才发送，全部 25 项保留。238 项研究回归和 87 项故障与验收工具回归通过。 [真实修订与复审回放](deep-research-evidence/d3-design-only-repair-and-counted-review-20261128.json)

候选 `f5b8d7451` 沿用原事实批及冻结修订，首批设计复审核验输入计数为 9,310 Token，新增 10,598 Token，累计 85,756 Token，含沿用步骤的实测时间约 280 秒。真实回执引用显存捕获数组，旧审核器只接受该处的标量路径，停止后续批次。新版仅展开已声明捕获记录的两项字段，仍要求有实质测量内容的绑定。原始回执逐字离线回放，引用问题消失，原有三项失败意见保留，涉及 RGB 到 SH 的映射及频带调度、渲染和共享训练规则。新版生成请求保留 14 条原证据，计 31,884 字节。239 项定向回归通过。第二批设计复审、整答终审和发布仍未执行。 [真实计数复审及引用回放](deep-research-evidence/d3-counted-design-binding-real-20261128.json)

候选 `893f6cfbf` 沿用冻结规划和取证，单次重新生成四组方案。新增 5 次生成、48,576 Token、140.41 秒，计入沿用的规划和取证后共 65,953 Token。完整首轮科学审核通过 27 项中的 24 项，共享检查点、四臂复制与等优化步预算通过核验。剩余问题是屏幕中心梯度不能代替完整世界位置梯度、原方案漏掉各组共用的世界与视空间过大高斯剔除、峰值显存窗口未覆盖初始模型加载。修订响应把同一未解决前提同时写进顶层字段和 JSON Pointer 编辑，旧解析拒绝，未进入复审或整答终审。修复 `7ac22d4a5` 在同一冻结输入中补充这三项执行约束，保留 14 条证据，输入 31,931 字节。原修订回执离线编译时只合并一致的重复字段，保留 10 条来源事实和 3 项未解决前提，仍需科学复审。319 项定向回归通过。 [首次完整科学审核和修订回放](deep-research-evidence/d3-renderer-execution-real-20261128.json)

候选 `1f866279c` 沿用相同规划和证据重新生成。新增 7 次生成、70,802 Token、174.41 秒，连同沿用步骤累计 88,179 Token。首轮科学审核通过 25 项中的 22 项，指出共享预训练规则绑定不全，以及最后一次不透明度重置后立即测试会影响质量测量。修订以明确的优化步骤补齐训练规则并安排重置后的继续训练，通过结构检查。随后复用 1 个来源事实批次、实际完成 2 个设计复审批次。下一批若按输入实测及输出预留发送，将需要累计 103,084 Token，已在发送前停止。已返回的审查还指出内参重复缩放，以及不能把论文的视空间密化筛选替换为世界梯度门槛。修复 `2fd13e530` 区分筛选、克隆位移与优化方向，并明确共享训练、只缩放一次内参、不透明度重置后的继续训练。预算中止现在保留已核对的审核前缀及未发送的范围。离线回放恢复 3 个已处理批次的意见，9 项需求尚未复审；新生成请求保留 14 条原证据，输入 31,925 字节。科学复审、整答终审与发布仍未完成。 [预算中止实测与回放](deep-research-evidence/d3-execution-v7-budget-stop-real-20261128.json)

新版对支持输入实测计数的审核尝试合并重复携带整份方案的设计批次。用同一 D3 修订和原始账本重放，先逐字复现原 5 个审核请求，再把 4 个设计复审批次降到 2 个。设计复审总输入从 136,635 降到 70,726 字节。25 项检查逐条保持原义务、方案字段、证据原文和许可范围，事实审核请求与已核验回执均原样复用。新设计批次各为 35,004 和 35,722 字节，实际发送前仍要求供应商实测计数并通过 100,000 Token 预算预留。旧运行继续按原请求恢复。409 项定向回归通过，本次无外部调用。真实修订复审、整答终审和科学验收仍待完成。 [原请求与合批回放](deep-research-evidence/d3-counted-review-repack-20261128.json)

候选 `f325ad960` 用同一冻结题和引文单次验证，生成消耗 12,155 Token，约 58 秒，计入沿用的规划和取证共 29,532 Token。真实回复将共享渲染、优化及各臂干预集中在一个 2,843 字符的行动字段，超过 1,600 字符上限，首稿被拒。原回执保留，未进入科学审核或发布。离线把共享规则逐字挪到共享训练后，单字段长度合规，展开方案仍为 24,512 字节，超过 24,000 字节上限。新版要求把公共规则只定义一次、各组引用同一规则，同时声明单字段与整体目标，保持原科学检查和容量限制。新生成请求为 31,912 字节，证据原样保留，324 项定向回归通过。未追加模型调用。 [真实生成与容量回放](deep-research-evidence/d3-repacked-run-and-shared-fit-capacity-20261128.json)

候选 `e9379a1cf` 单次生成并编译通过，方案为 18,956 字节。真实调用新增 3 次、27,599 Token，约 92 秒，计入沿用步骤共 44,976 Token。8 条论文事实通过审核。首批设计审核返回配对数组整体引用和不存在的步骤编号，批次被拒，后续审核未发送。新版设计审查使用方案中已有的步骤及状态 ID 定位，服务端将精确 ID 还原为原路径再验证，未知 ID 或越界路径仍拒绝。离线夹具仅替换两条无效路径，9 项检查均可解析，论文原文能否核实父子优化器状态这一项仍为未解决。旧事实审核请求逐字不变，两批设计审核的检查项及证据范围保持一致。329 项定向回归通过，本次修复后未再调用模型。 [真实生成、事实审核及设计引用回放](deep-research-evidence/d3-shared-fit-real-and-review-pointers-20261128.json)

候选 `b569bad8a` 保持首稿原样，按逐字相同的请求复用已通过的 8 条论文事实。两批真实设计审核和一次整答终审共新增 32,067 Token、约 71 秒，累计 77,043 Token。25 项科学检查全部通过。终审要求明确标注所引片段未说明父子优化器状态的具体处理。旧终审程序还把单篇编译报告误判为缺少九种方案内容，导致真实缺口无法送修。修复后重放同一原始终审，审核状态有效，只保留优化器状态说明这一内容缺口。修订请求从 63,711 降为 30,330 字节，保留固定要求和已核验事实，进入 32,000 字节的请求窗口。沿用旧账本的本地预算预检仍拒绝预留，补写、复审和发布均未发送。405 项定向回归通过。 [科学审核及终审修订回放](deep-research-evidence/d3-design-review-passed-and-final-audit-replay-20261128.json)

新版允许共享实验修订在原估算预留失败后使用供应商的实际输入计数。原 30,330 字节请求实测为 8,671 Token，含输出额度和余量共预留 13,791 Token，在沿用的 77,043 Token 账本上通过原定标准预算。只发出一次输入计数，实际生成在预留后截停。另用仅补写证据范围的一处边界说明构造离线夹具，确认可复用事实审核，但现行科学复审仍需要两批设计审核，之后还需整答终审。仅扣除修订输入后余 14,286 Token，低于此前两个设计审核和一次整答终审的实际输入总量。此对照说明沿用原审核路线缺少预算余量，尚未测量未来各批的真实用量。441 项定向回归通过。 [实测输入及后续预检](deep-research-evidence/d3-measured-remaining-repair-20261128.json)

候选 `963a478a4` 保持已核验的四组方案、25 项科学审核及全部引文，编译时只加入所引片段对优化器状态处置的支持边界。此前输入计数后本地驱动曾拦住生成，旧隔离预留保留。逐字核对请求身份后使用该实测计数执行一次真实终审，新增 11,995 Token，约 37 秒，累计 12 次生成、89,038 Token。终审完整性和一致性通过，零缺口，隔离发布状态为完整。9 个引文在原始 3DGS v1 第 2、5、6、7、8、9 页逐字匹配。原样交付隔离 Java 工作区，核对机器原稿、可编辑成果、任务级 PDF 权限、重复投递和重启后找回。交付没有触发模型。388 项定向回归通过。此次沿用原规划及已通过回执，属于 D3 同题开发验收。 [终审、引文与隔离成果](deep-research-evidence/d3-provenance-final-complete-and-delivery-20261128.json)

候选 `006f4008e` 从空运行执行固定 D3 一次。Luna 自行规划及取证，取得 93 段证据，14 段进入 Terra 生成请求。7 次生成、34,962 Token、125 秒后以未能定论结束。原文每第 8 张测试照片被翻译为每 8 张取 1 张，数字硬检查因原文未独立写数字 1 拒绝了该事实。新版只在同一引文和相同抽样间隔支持时消解这一个数字，错误间隔、训练样本或其他数值仍需单独核验。使用原始回复重放，原首稿的消融范围问题仍被拒；原修订通过事实预检并逐字核对第 8、9 页。沿用该修订继续之前未发送的真实科学审核，新增 3 次、26,479 Token，累计 61,441 Token。22 项中通过 20 项，梯度阈值单位与条件效应报告仍待补齐，未进入终审及完整发布。新生成指令明确共同训练校准、组间同口径及条件效果的报告方式。新请求 31,689 字节，原 14 条证据全数保留，423 项定向回归及最终提示定向测试通过。 [空运行、原回执续验及容量预检](deep-research-evidence/d3-fresh-ordinal-and-scientific-scope-20261128.json)

沿用同一题的五次规划和取证，Terra 新生成一次，共 12,158 Token。结构编译把 22,326 字节草稿展开为 24,952 字节，旧规则在此拒绝。候选 `57cea9fc1` 只对与因素定义完全相同的操作副本去重计量，计量值为 23,436 字节。所有展开步骤和绑定完整保留，旧拒绝回执未被改写。同一回复离线通过结构和科学预检，357 项定向回归通过。随后实际核验新增 3 次、22,582 Token、约 50 秒，累计 52,131 Token。第三批返回了稳定指标 ID，但原解码只接受步骤和状态 ID，后两批停发。新版离线解码验明三批中的 16 项，15 项通过，组内效应检查通过，克隆位移仍缺带符号的世界位置梯度采样规则。原自动修订输入为 37,045 字节，超出 32,000 字节上限而未发送。新版生成说明补充采样及聚合要求，离线请求 31,875 字节并保留原 14 段证据。此轮未进入整答终审或完整发布。 [容量修复及真实核验回执](deep-research-evidence/d3-operation-capacity-and-metric-review-20261128.json)

候选 `47bae25a3` 逐项核对原回执中先完成的八条论文事实，把这些事实锁定后仅修订已确认的设计缺口。保留完整方案、所有要求、未审核项和十段必需原文，修订输入由 37,045 降至 31,922 字节。358 项定向回归通过。随后沿用原预算记录，实际只发出一次修订，新增 8,386 Token、约 23 秒，累计 60,517 Token。回复指定了先从当前更新的反向传播取得带符号的世界位置梯度，再用更新后的父高斯位置进行克隆。回复的训练操作为 1,742 字符，超过 1,600 字符的结构上限，原拒绝回执保留。新版要求只做必要编辑、保持因素操作与步骤副本一致，离线输入 31,906 字节。由原方案构造的三处最小编辑夹具通过完整结构校验，计量 23,683 字节，八条事实不变。新版尚未真实修订或进行科学复审。 [按已核对事实修订](deep-research-evidence/d3-verified-prefix-repair-20261128.json)

同一最小编辑夹具的复审预检没有事实硬错误，但完整复审请求为 39,933 字节，现有分批未产出可发送的请求，零新增调用。下一步优先验证复审分批容量，避免先生成新方案却无法复审。

候选 `316def99a` 在 35,000 字节档无法分批时尝试已有的 36,000 字节实测计数档，事实批次仍受 32,000 字节上限约束。最小编辑夹具从无批次变为一批事实和四批设计，最大 35,816 字节，覆盖 23 项且复用八条已核验事实。361 项方案与传输回归、31 项外部故障与恢复回归均通过。沿用原规划和 14 段证据，新版真实生成完成，形成三批审核。前两次调用新增 18,518 Token，连同沿用账本累计 35,909 Token。首批事实审核未能推进，因为数量校验把“数据集的一个场景”识别成数量，并接受了前文页眉里的数字作为候选依据。修复后只把明确的“列为数据集的一个场景”识别为归属，真实计数仍须原文支持，页眉编号不能提供数量。离线沿用原模型的八项审核回复，正常经过事实校验并到达首个设计批次。原拒绝结果保留。 [分批和数量核对](deep-research-evidence/d3-counted-review-fallback-and-context-20261128.json)

候选 `000e0ccb5` 复用这八条事实的保存回复，只发送其余设计审核。真实续验新增两批原方案审核、一次修订和两批修订复审，共五次、53,343 Token。累计已结算 89,252 Token。下一批实测输入后，加上输出上限和安全余量的预算预留将使累计占用达到 104,311 Token，未发送该批。原方案审核指出高斯增删发生在当前反向传播和 Adam 更新之间，缺少父子当前梯度处理规则，且设备显存采样无法保证瞬时峰值；修订复审另指出 RGB 到球谐系数初始化和反向传播前梯度清零未写清。新版生成说明合并这些规则，经离线预检为 31,962 字节，14 段证据保持一致。尚未生成新版报告或通过整答终审。

新版 D3 沿用原规划和取证，真实执行生成、事实修订及两批修订复审，新增四次、33,337 Token，累计 50,728 Token。事实修订收窄了关于论文消融的表述。设计复审返回了按因素和预算 ID 表示的引用，以及配对状态清单，旧解码拒绝该批。新规则仅解析方案中实际存在的 ID 和指定配对清单，清单不能代替支持通过判决的实质字段。重放原回复后验明八项设计检查中的五项通过，三处仍需修正：训练 SfM 描述子的生成与保存、共享准备上限覆盖共同预训练、逐臂显存加载与测量顺序。余下用户要求批次未发送，未发布报告。

H5-DoRA 首轮的提纲把训练显存归入存储，共享方案入口又没有把提纲保存的指标字符串送入方案约束。新版在提纲中独立标明显存，与落盘存储区分，并用同一指标清单构造请求、预算预检和结构校验。原提纲回放得到质量和显存两个必测域，保留 11 段必需证据及 7 段可选证据，输入为 31,895 字节。H5 未追加模型调用，保留原首次验收结果。 [D3 审核回放和 H5 指标范围](deep-research-evidence/d3-h5-review-bindings-and-metric-scope-20261128.json)

H5-DoRA 以冻结题做开发复测，复用原提纲和证据。候选 `3ba4c5bcf` 真实生成一次，用量 11,991 Token。方案同时包含任务正确率与峰值训练显存，初次编译拒绝了标成共享的克隆步骤。候选 `78dfdbed3` 只在单个克隆步骤的每个产物都被四臂消费、无共享消费者且没有隐式预算或共享更新时恢复克隆归属。原模型回复直接通过新版结构检查，未重发生成。两批真实续审用量 14,001 Token，事实批通过，设计批因未加前缀的步骤 ID 停止。新版只解析能精确匹配符号 ID 的路径，保留数字下标和原始回复。重放后确认三项设计检查有缺口，涉及划分非空及矩阵布局和归一化轴。原题首次验收不改判。

设计审核的新版流程在核对完事实和设计、并确认实质缺口后先进入一次修订，剩余用户要求留到修订后逐项核验。H5 原两批回复重放可延期两批共 11 项用户要求，修订请求预检为 29,264 字节。新生成说明要求明确张量形状、轴和划分非空条件，输入 31,889 字节，保留原 18 段证据。492 项相关测试通过。 [H5 克隆、引用及提前修订记录](deep-research-evidence/h5-dora-clone-and-early-design-repair-20261128.json)

候选 `3bc2c8eb0` 沿用原事实和设计回执，完成一次修订和三批实际复审，新增四次、39,233 Token。合计本次开发复测新增七次、65,225 Token，含旧规划共 84,059 Token。六项事实和八项设计均通过，11 项用户要求中仍有五项未通过，集中在按论文确定数据任务、原始配置和可执行资产清单。未到整答终审或发布。

核对冻结版 DoRA 原文第 5–6 页的训练集组合、逐任务测试和任务名称，以及第 13 页表 8 的 LLaMA‑7B 配置。表 8 的题注和数据此前已被项目读入，但两段均未进入生成。新逻辑在用户点名用某篇论文的模型设置为依据时，保留同一材料、版本、页和来源上下文内的配置题注与数值。重放正常合成入口，表 8 两段进入请求，质量和显存仍为必测域，合计 18 段证据、31,996 字节，零新增模型调用。数据任务清单的获取与保持仍需验证。 [真实续验及基线配置回放](deep-research-evidence/h5-dora-clone-and-early-design-repair-20261128.json)

候选 `37f2d95ca` 通过正常取证和合成入口保留 DoRA 第 5 页的合并训练与逐任务测试说明、第 6 页的八项任务和正确率表头，以及第 13 页表 8 的配置。18 段证据进入生成请求，质量与峰值训练显存仍为必测域。实际开发复测复用旧规划，新增 6 次 Terra 调用、53,122 Token，累计 71,956 Token。一次事实修订后，7 项事实、6/8 项设计和 9/11 项用户要求通过。行范数的操作数仍有歧义，逐任务样本数和原始验证集划分也未由所引片段证实。未到整答终审或发布。

复审把原有的四臂对比权重误读成 A、B 互换。核对计划契约和原始方案后，三组权重都与 00、10、01、11 的组序相符。候选 `ac78a253d` 在设计复审中直接说明组序和二进制因素编码，生成及修订要求写出范数的完整操作数、归一化轴和断梯度的位置。离线重放未改变事实审核请求和原审核目标，最大复审批次为 33,003 字节，生成请求为 31,836 字节，423 项相关回归通过。本次修改未重新生成方案，首次独立结果与本轮开发复测的判定均保留。 [原文绑定、真实复测和复审请求回放](deep-research-evidence/h5-dora-baseline-split-and-evaluation-20261128.json)

H5 的原题要求以论文设定为依据完成方案，并标明必要的新选择。逐任务原始样本量及验证划分源于取证子问题。候选 `14cc80fc0` 保留这些子问题用于取证和最终正文审核。科学复审以完整原题和四项交付标准为准，依然逐项核验八个设计环节和全部论文事实。使用原方案及冻结证据回放，事实审核请求保持一致，复审由四批降为三批，407 项相关回归通过。该回放未对原复测改判。 [审核范围回放](deep-research-evidence/h5-dora-deliverable-scope-20261128.json)

同一候选发出一次真实生成，新增 12,502 Token，含沿用规划累计 31,336 Token。方案先构造完整方向矩阵，再沿第 0 轴求逐列范数，B=1 只切断范数的反传。方案明确所引片段缺各划分样本量和验证集细节，提出在拟执行前核对八个官方测试清单、非空条件和训练测试互斥。方案通过本地结构约束及事实预检，已保存原始回执，三批科学复审的预检均可装入请求窗口。本次真实调用止于生成，科学复审、终审与发布均待验证。 [真实生成和回执](deep-research-evidence/h5-dora-deliverable-scope-20261128.json)

续审沿用原始方案和账本。两次 Terra 调用新增 15,059 Token，8 项论文事实均通过，8 项设计检查通过 6 项。归一化、断梯度和四组效应通过。数据准备只按内容哈希检查重叠，未验证跨划分成员身份。质量指标也缺少足以复跑八任务准确率的输入、候选和计分边界。复审按规则先停在这些设计缺口，原题的四项交付标准尚未取得真实审核结论。

一次定向修订新增 9,855 Token，整条开发复测累计 56,250 Token。原回复补写了成员 ID 核验以及八项任务的字段、模板、续写和截断规则，但一条动作路径附带空数组 `parameters`，被原修订格式拒绝。新版编译器仅在替换已有步骤的动作文本时消除这一空字段，仍拒绝非空参数和其他路径的附加键。249 项相关回归通过，原回复保持不变。离线重放保留全部原论文事实，修订通过结构校验及事实预检，复审请求可装入三批。新任务也会直接提示成员身份与内容核对，以及可复现的计分定义。新版真实科学复审、正文终审和发布均待验证。 [续审和修订回放](deep-research-evidence/h5-dora-scientific-review-and-evaluation-repair-20261128.json)

在新的隔离库沿用已保存的修订与原账本，复用请求完全相同的八项事实审核。两次真实 Terra 调用新增 21,650 Token，本开发案例累计 77,900 Token。修订后的样本身份和计分流程在设计审核中通过。最后一批引用多带一层 `/proposal/`，原审核终态为格式无效。新解析器只去掉一层指定前缀，再按原规则检查精确路径、对象和原文绑定。原回执离线重放验证了 20 项中的 19 项，唯一失败仍是实际权重存储布局与列范数公式的双向映射及逐层检查。新生成说明要求交代该映射，冻结材料的请求预检为 31,984 字节，409 项相关回归通过。本轮保留原判和回执，尚无正文终审或发布。 [真实续审与绑定回放](deep-research-evidence/h5-dora-revised-review-pointer-and-layout-20261128.json)

候选 `58095971c` 复用同题规划和取证，真实生成明确把 `[out,in]` 存储矩阵转为 `[in,out]` 的数学矩阵，计算后转回。六项事实和权重布局通过复审。剩余设计缺口是固定 1000 次更新与训练池遍历规则未衔接。一次定向修订补充逐轮洗牌、无放回遍历、跨轮补齐批次及第 1000 次更新停止，不保证遍历全池或沿用论文三轮。复审复用六项已核验事实，设计回执的多条引用指向完整操作对象。解析器仅对无参数的操作将该引用落到动作文本，有类型参数的操作仍需精确绑定。用原回执离线验证了六项事实和八项设计，410 项相关回归通过。矩形矩阵的独立数值核对确认两种布局前向等价、断梯度只改变反传。 [布局、训练规则和审核回执](deep-research-evidence/h5-dora-tensor-layout-and-sampled-budget-20261128.json)

复用前两批已核验回执，仅发送四项原题要求的审核。Terra 回复全部通过，但一项附有九处已供应的引文，超过原格式的八处上限。新版仅对范围全部为原题要求的审核包将单项上限设为十二处，其他审核包和证据绑定检查沿用原规则。保留原回复和原判，离线按新版解析并核对绑定，18 项科学检查均通过，151 项相关回归通过。该开发案例共 6 次新增 Terra 调用、57,230 Token，含沿用的规划取证共 76,064 Token。仍待真实正文终审和发布，不计独立留出通过。 [原题要求审核和证据上限回放](deep-research-evidence/h5-dora-tensor-layout-and-sampled-budget-20261128.json)

H5 续验复用全部科学回执，编译出带 11 处引用的正文。以冻结文件哈希核对两篇 PDF，全部引文经文本规范化后均唯一匹配物理页。两处 LoRA 引用在运行中只有章节定位，物理原文均在第 3 页。旧测试快照缺少产品现有的正文精确计数标记，首次终审在发送前因保守容量估算中止。隔离副本启用现有路径后只发出一次真实终审，新增 11,556 Token，全案例累计 87,620 Token。正文前后一致，但训练提示、答案编码和训练损失掩码的执行细节仍不足，若干论文背景补查亦只获部分覆盖。该结果保留，发布未执行。

新版将训练输入模板、目标编码和损失掩码的检查前移到共享方案的生成及科学复审，可接受固定并可验证的训练实现作为依据。离线回放保留原事实审核请求和证据身份，生成请求 31,977 字节，设计复审批次 32,863 字节，411 项相关回归通过，未追加模型调用。修改后实际生成、正文终审、隔离发布和独立留出仍待复验。 [正文终审、物理引用与训练模板回放](deep-research-evidence/h5-dora-counted-document-audit-20261128.json)

D2 标准预算旧回执中，跨论文帧率的四个评测设置观察分别以 3 项和 1 项发出事实核验，另有一次独立的可比性命题审核。新版对设置观察复用普通比较事实审核的每批上限，并逐批检查输入容量。用同一原稿和原文回放，四项设置可在 16,857 字节内合为一批；若输入超限仍拆批。逐目标引用与独立的可比性判定均保留。224 项相关回归通过，本次零模型调用，历史报告和续验结果不改判。是否能在标准预算内完成新版整答仍需真实验证。 [设置观察合批预检](deep-research-evidence/d2-scope-four-observation-batch-replay-20261128.json)

候选 `f4888e75e` 在标准预算下从头执行冻结 D2，两篇本地 PDF 哈希相符。此次实际写出三个设置观察并合成一批，后续可比性命题仍单独审核。本轮没有触发四项合批分支。终审已发出但发生代理错误，未得到可确认结果，运行在核验阶段暂停，没有重发或发布。13 次调用已结算 64,045 Token，终审另保留 30,641 Token 预约，账本总数为 94,686。代理错误写入日志时距启动 183.12 秒，最终暂停快照的账本墙钟为 3,533 秒。按原时限保留该次未通过记录，两处时间记录均保留。

暂停前九条已核验论断保留在隔离库，26 处文本引文和同表 Mip-NeRF 360 的 10 个数值已与冻结 PDF 核对。两条原稿分别用“这些引文”和“该示例引文”限定未知信息，旧硬检查仍拒绝了它们。新版只在本条所有引文都具备可核对的全文原句、页码和片段位置时识别这类表述，整篇论文缺失断言仍被拒绝。原回执离线回放，两条进入待语义核验，未重新发送；272 项相关回归通过。 [运行回执与引文范围回放](deep-research-evidence/d2-four-observation-standard-live-20261128.json)

D2 原始核验回放确认，运行到 67,245 Token、15 次生成时还有三次生成空间，但把整答审核输入字节数用作预留后，修订输入限额变成了零。新版仅在初稿事实修订因该估算被拦下时，对已通过事实核验的正文及其引文进行一次只计数请求。27,755 字节输入返回 7,956 Token，计入审核输出和封装余量后预留 12,480 Token，15,087 字节的修订请求进入待发送阶段。查不到计数时沿用原估算，材料权限撤销时不发计数请求。总预算保持 18 次生成和 100,000 Token。本轮没有生成、重新核验或发布，166 项定向测试通过。 [D2 预留回放与真实计数](deep-research-evidence/d2-counted-repair-audit-forecast-replay-20261128.json)

随后在同一原始 15 次生成的账本前缀上开隔离续验，原运行已经发出的历史整答请求单独保留。续验新增修订、独立复核和整答审核各一次，共 16,847 Token。该分支共 18 次生成、84,092 Token、约 166 秒。9 条已核验论断保留，2 条修订通过事实核验；整答审核仍认为额外处理成本交代不足，隔离库保存部分报告。按调用摘要重建实际修订输入，曾支持详细成本回答的三段引文均可用，但修订只用了密度调整的引文，省略了具体设置和成本未单列的边界说明。未写入现用工作区。 [标准预算三步续验](deep-research-evidence/d2-counted-repair-three-stage-real-20261128.json)

为成本单元补上区分训练工作量和单项操作开销的修订要求后，用同一冻结账本前缀隔离复验一次。新增三次生成，消耗 17,070 Token，合计 84,315 Token。原始 3DGS 成本草稿补齐了训练配置、操作与引文边界。独立核验引用了正文未出现的 α 术语，未指出草稿中哪句话将训练工作量误当成单项开销，并退回该条。最终保留 10 条已核验论断，整答仍有成本缺口，隔离库保存部分报告。 [成本修订与核验原始回执](deep-research-evidence/d2-cost-target-repair-real-20261128.json)

新版双论文修订核验要求每条退回意见引用待审正文或条件里的原句。用保存的真实核验响应离线回放，成本条改记为核验响应无效，仍不发布，速度条继续通过。旧运行保留原核验协议和结果。此回放未调用模型，也未替代按新版协议进行的独立核验。

复用已保存的修订草稿，按新版协议只执行独立核验和整答审核，新增 13,047 Token，隔离分支共 18 次生成、84,695 Token。两条修订均通过，保留 11 条内容。整答六项均覆盖，一致性通过。发布仍为部分报告，因为检索时的三条依赖缺口留到了交付。离线回放修正了已核验子项的缺口处理，原始检索记录保留。跨论文 FPS 和同口径数值示例的遗留缺口已在回放中清除。显存建议自身仍缺一侧通过事实核验的绑定，发布门槛保留。 [两步续验与发布缺口回放](deep-research-evidence/d2-bound-repair-verification-real-20261128.json)

显存建议的原始引文均能对应到同一次整答审核中独立核验通过的事实。新版发布检查在这个条件下消除检索调度留下的缺口。复用完全相同的 11 条内容与原始整答审核记录，隔离数据库保存完整报告，原检索记录保持一致。通过本机 Java/Python 接口交付并重启 Java 后读回相同内容，验证了两篇 PDF 的引用页、重复交付抑制及跨任务文件隔离。本次没有调用模型。 [条件建议发布与交付回放](deep-research-evidence/d2-conditional-advice-publication-delivery-20261128.json)

从源码 `e183b5296` 在同一双论文开发题从头执行一次。Luna 6 次共 20,403 Token，Terra 10 次共 61,631 Token，总计 82,034 Token、194 秒。11 条内容通过条目核验，六项整答要求通过五项，唯一缺口是球谐系数、协方差和蒸馏对初学者的解释。对照两篇原始 PDF 核对了 38 处引文和 LightGaussian 第 6 页两行共 10 个数值。两篇论文的生成请求均含术语解释要求，实际输出仍有遗漏。运行在剩余预算内未能发出术语修订，隔离库保存部分报告。此次没有复用阶段回执。 [新版从头运行及原文核对](deep-research-evidence/d2-current-release-fresh-real-20261128.json)

新版在新手论文比较的首轮机制单元中接收结构化术语释义，校验术语与正文的首次出现位置后合入同一段话，与正文一起做事实和整答核验。输入权限和可引用材料维持原有检查，异常释义不替换草稿。用上次从头运行的取证结果离线重建请求，两篇论文生成输入分别为 23,791 和 23,982 字节，保留原请求可见引文及全部必需证据，联合比较输入一致。292 项相关回归通过，本次未调用模型。

结构化释义版从头执行同一冻结题，16 次生成共 83,038 Token、165 秒。原始 3DGS 的首轮释义已进入正文。LightGaussian 的 `float16` 释义含数值，旧版校验拒绝了整组释义。新版逐条处理，离线回放保留其中四条格式合规的释义，正文引文及其他单元保持一致。此次从头运行保存部分报告，整答审核仍要求解释两种表示与压缩操作的关系，并让显存选择的条件对应到两篇论文的证据。复核了 32 处原文引文及同表 10 个数字。逐条释义修复的 247 项定向回归通过，回放未调用模型。 [首轮释义真跑与逐条回放](deep-research-evidence/d2-glossary-fresh-and-isolation-replay-20261128.json)

针对上述两个缺口，生成请求在看到剪枝与恢复的直接引文时，要求在同一单元先交代被压缩的表示和剪枝后恢复的作用。显存建议要求用所引论文的观察说明测试安排，保留同条件测试、按显存和画质结果选择的核验约束。在上次从头运行的取证结果上离线重建三个生成阶段，保留了原有可见引文和全部必需证据。输入分别为 21,940、23,887、23,999 字节，均在预算内。292 项相关回归通过，本次未调用模型。

从源码 `fe44b59b9` 从头执行同一冻结题，15 次生成、83,218 Token、149 秒。11 条内容均通过条目核验，压缩机制通过整答审核，首轮释义没有格式错误。显存建议已引用论文证据并说明同条件实测，整答仍指出没有明确写出何种测量结果对应哪一种方案。该问题同时记录在显存义务和整答范围，隔离库保存部分报告。另核对了 39 处原文引文和同表 10 个数值。 [机制与显存建议从头验证](deep-research-evidence/d2-mechanism-advice-fresh-real-20261128.json)

新版显存建议绑定两篇全文中的方法名称，在同条件实测后分别处理只有一种方案达标、两种同时达标及都未达标三种情况。247 项定向回归通过。复用上次从头运行的账本前缀与 10 条已核验内容，只对新增选择分支做一次独立建议核验及一次整答审核，新增 14,851 Token。该隔离分支共 16 次生成、87,593 Token。整答六项均覆盖且一致性通过。发布仍保存部分报告，唯一残留是原始 3DGS 的旧联合取证缺口。建议审核已绑定其显存段落，但用于发布的已核验数据没有保存这条建议审核的证据绑定。 [显存选择分支与整答核验回执](deep-research-evidence/d2-pairwise-memory-review-real-20261128.json)

显存建议核验通过后保存四条原文证据绑定，并在发布时对照原建议、证据版本及整答审核。只有两篇论文的原文前提均有效时，才清除相应的联合取证缺口。用上一轮真实建议核验的同一请求指纹离线回放，复用原整答审核，11 条公开内容和原检索记录均保持一致，隔离库状态为完整。通过本机工作区接口交付，重启后读回相同报告，并核验两篇引用页、重复交付抑制和跨任务文件隔离。239 项相关回归通过，本轮没有调用模型。 [建议证据传递与完整交付回放](deep-research-evidence/d2-deployment-review-delivery-replay-20261128.json)

从 `e74303198` 从头执行 D2 时，模型把原请求的一个逗号改成了分号，格式修正仍保留了改写。运行在规划校验结束，3 次 Luna 调用、7,794 Token、23 秒，没有开始取证或生成报告。新版只在原请求中能唯一定位摘录时恢复逗号或分号，随后仍执行逐字校验。使用原响应回放实际规划节点，旧版两次响应均被拒绝，新版接受第一次响应并生成两个规划项。183 项相关回归通过，回放没有新增模型调用，完整从头执行仍待验收。 [真实运行与规划回放](deep-research-evidence/d2-literal-plan-separator-fresh-stop-and-replay-20261128.json)

从 `e3b139248` 从头执行同一题，规划经一次格式修正后通过，本次没有触发分隔标点恢复。隔离运行共 17 次实际模型生成请求（12 次普通计数、5 次终审预留），87,309 Token、205 秒。保存部分报告，9 条内容通过核验，27 个引文与对应物理页文字一致，另有一处表格引用待逐行核对。原始 3DGS 的表示说明修订后仍被数值校验拦下。逐一移除候选词复现后，确认后句的“不是”使前句“一组高斯”误当成实验组数。新版将否定对照检查限定在描述该组高斯的句子内，原修订不改一字即可通过数值预检，仍需语义核验。整答仍缺两个版本的完整机制对照及显存受限时的选择条件。没有自动重复提交，未执行工作区交付。 [修复后的从头运行与数值检查回放](deep-research-evidence/d2-separator-v2-fresh-partial-20261128.json)

上次生成输入只包含 8 个逐篇单元、帧率可比性与同口径示例。规划虽然保留了显存选择标准，却把它放在逐篇结果义务下，没有生成建议目标。新版在用户确实要求显存条件下的建议、规划只把该标准归到一个双论文事实义务时，为原标准单列一项联合义务。用原始规划和格式修正响应回放，两个请求指纹一致，六项原标准全部保留。重建三个生成输入后，原有 10 个目标全部保留，新增的显存建议要求同时核对两篇的证据，待实测再做有条件选择。三个输入分别为 23,939、23,078、23,947 字节，307 项定向回归通过，未发送模型。 [规划与生成输入回放](deep-research-evidence/d2-memory-joint-target-replay-20261128.json)

从 `819393de6` 从头执行，模型直接为显存条件下的选择建立了联合义务，并返回建议草稿。运行共 14 次模型生成、72,049 Token、144 秒。隔离库保存 9 条已核验内容，19 处引文与原页相符，同表对照的 10 个数值均与原始 PDF 的行列相符。前一次从头运行遗留的表格引用也核对了 10 个值。此次建议草稿把两篇完整标题作为方法名称，同时将方法身份的引文放在候选行，没有重复写进正文引用，旧编译器由此没有生成带两篇名称的建议。新版对完整标题的缩短须与已绑定论文标题完全匹配，方法身份引文须在相应目标许可的全文引用内。用完全相同的三个阶段响应回放后，建议草稿通过编译，带五条证据绑定，其余十条草稿保持一致。此次回放没有使用模型，也未给建议增加语义核验或发布证明。已发布部分报告仍缺跨论文帧率边界及显存选择，关于 LightGaussian 的“微调整个模型”表述亦未通过事实核验。 [从头运行与建议编译回放](deep-research-evidence/d2-memory-joint-routing-fresh-and-compile-replay-20261128.json)

前次真实响应还把两条表示与压缩机制摘要放进了跨论文帧率的评测设置，其中“微调整个模型”的表述未获事实核验。新版在该比较目标中略过标为方法或处理成本摘要的条目，仍核对每个条目的引用归属。回放原响应后，保留两篇论文的测试平台与对照口径，保留场景、渲染分辨率及计时口径是否对齐的限制，证据引用及另外十条草稿一致。232 项定向回归通过，回放未调用模型。帧率边界稿仍需单独事实核验，原隔离报告仍为部分结果。 [帧率评测边界回放](deep-research-evidence/d2-fps-boundary-compiler-scope-replay-20261128.json)

从 `90e059306` 从头执行，15 次生成、80,505 Token、143 秒。帧率比较边界和显存条件建议均通过核验，随部分报告保存。10 条内容通过，32 处引文与原页一致，10 个表格数值与原表对应。唯一事实拒绝来自画质单元对两组数据的概括。查阅 LightGaussian 第 6 页表 1，Tank and Temple 的 PSNR 相对未加星号的 3D-GS 上升，SSIM 与 LPIPS 的表现方向不同。修订预算检查未发出新请求。新版要求定性画质结论注明匹配的数据集和基线，遇到不同方向时按实际支持范围表述。保存输入回放保留 9 个重建证据包及原联合生成请求，各阶段低于 24,000 字节。本次修复回放无模型调用，尚无新版画质内容的真实核验。 [真实联合核验与画质输入回放](deep-research-evidence/d2-joint-gates-fresh-and-quality-scope-20261128.json)

从 `5610a35ae` 从头执行，14 次生成、75,447 Token、127 秒。画质结论明确使用重训的 3D-GS 对照，随帧率边界和显存建议通过核验并保存。共保存 9 条内容，原页核对 32 处引文、10 个表格值。唯一被拦下的生产成本单元有原文依据，但数值预检未识别中文并列写法“7K和30K迭代”。数字规范化现识别带迭代单位的该写法，原草稿和引用不改即可通过数值预检。将 30K 改成无依据的 31K 后仍拦截。120 项定向回归通过。该回放未调用模型，原库保存结果仍为部分，完整答复的独立语义核验与交付待验收。 [画质从头验证与迭代数回放](deep-research-evidence/d2-quality-scope-fresh-and-iteration-precheck-20261128.json)

同一原稿的拟合成本条目随后在隔离分支通过独立语义核验。只提交该条目与原四条引文，一次调用新增 3,809 Token，沿用原账本累计 79,256 Token。原从头运行及已存部分报告未改动，隔离分支尚未做整答终审或工作区发布。 [单条语义核验回执](deep-research-evidence/d2-quality-scope-fresh-and-iteration-precheck-20261128.json)

将已核验的拟合成本条目与原 9 条合并，在隔离分支沿用原账本做一次整答终审。新增 9,587 Token，累计 88,843 Token。10 条都保留，三个研究义务全部覆盖，整答只剩比较表的原始 3DGS 渲染速度单元为空。生成响应中该单元为空，当轮已获取的论文首页有自己的实时渲染结果，但六段优先阅读没有选它。新版优先阅读已选 PDF 中作者自己的直接速度结果，同时保留测试协议导航，供生成与核验使用。保存证据回放在同样的六段上限内选入物理第 1 页，仍覆盖两篇论文。258 项定向测试通过，读取回放未调用模型。整答仍为部分结果，补齐该单元后的核验和工作区交付尚未完成。 [整答审核与速度来源回放](deep-research-evidence/d2-integrated-audit-and-owned-speed-read-20261128.json)

从 `dc3faf4a2` 从头执行，17 次生成、79,321 Token、146 秒。原始 3DGS 渲染速度单元引用首页示例及硬件例外，通过事实核验并写入比较表。部分报告保存 9 条，27 个引文与原页一致。此次 LightGaussian 第 6 页的原表和重训表注都进入检索结果，但阅读未保留原表，生成阶段没有可绑定的表格单元。新版在用户明确只要一组数字示例时，优先读取目标材料中可核查的表格以及能唯一匹配的同版重训注释。不改原引用、匹配规则或预算。回放在相同六段窗口内保留原表、重训说明和原始 3DGS 的速度来源，259 项定向回归通过，回放未调用模型。数字示例和额外处理成本仍未通过本次整答验收，完整工作区交付未执行。 [速度验证与原表阅读回放](deep-research-evidence/d2-speed-read-fresh-and-matched-table-replay-20261128.json)

从 `74550c642` 从头执行，13 次生成、71,503 Token、116 秒。第 6 页原表和重训注释进入生成，同表比较的 10 个数值可逐项在原页核对。原始 3DGS 速度及 LightGaussian 额外处理成本通过核验。报告保存六条，18 处引文可逐字定位。整答仍为部分结果，数字示例已通过终审，但原始 3DGS 的同一示例检索缺口仍残留。另有两条表述将球谐频带数当成阶数、没有限定存储比较基线，一条含未被引用建立的论文范围结论。显存建议使用了“若只有一者满足显存上限，优先考虑该方案”的实测条件句，旧规则将其当成提前推荐。新版识别这条有条件选择规则，并只在两篇标题与两个获准全文引用可唯一对应时纠正候选身份。原响应回放通过建议编译，两种方法的选择条件均保留，未调用模型。此回放不授予语义核验，且本次实际保存的报告仍不完整。 [同表、成本实测与建议回放](deep-research-evidence/d2-matched-read-and-cost-fresh-20261128.json)

在原整答审核回执中，同口径数字示例的结论和表格数值都已绑定并获通过，另有一条引用同一表的定性说明。旧发布规则要求审核只绑定数字示例本身，因而保留了原始 3DGS 的检索缺口。新版仍要求独立核验、两行同组数据、原文版本和审核指纹一致，只额外接受已通过核验且引用同一原表的定性说明。隔离发布回放保留原六条内容和其他六个缺口，移除一条旧检索缺口，原检索账本、原报告和用量未变。另修复两处预检，同一表示草稿中的“引文未给出”只限定到可逐字定位的引文，新手括注也不会让“一组高斯”变成实验组数。原草稿可进入语义核验，整篇论文缺失断言和未获支持的组数仍拦截。174 项定向回归通过，回放未调用模型。 [终审缺口与引文范围回放](deep-research-evidence/d2-matched-example-gap-and-quote-scope-replay-20261129.json)

2026-11-29，D2 冻结双论文再次实测，常规步骤由 Luna 执行，综合和核验由 Terra 执行。15 次生成共 78,628 Token，图执行 146 秒，均在预算内。发布为部分结果，共保留八条内容。按原 PDF 检查了 27 处引文和 10 个表格数值。同一数据组的数字例子和按实测峰值显存作选择的建议保留。原始 3DGS 的机制和额外成本条目仍因排他性表述未通过核验。Tanks and Temples 的另一条画质结论没有区分是否重训，已拒绝。数字例子的覆盖审核通过，但同时绑定了一条跨数据组的定性速度说明，其证据是同页原文文本，发布未因此撤销旧检索缺口。265 项定向回归通过。本轮未重跑，尚无完整成果交付或独立留出案例验收。 [本次原文核对与用量记录](deep-research-evidence/d2-scoped-storage-and-band-20261129.json)

同一 D2 发布回放发现，额外定性说明所引用的原文与结构化数字来自同一页同一张表。发布现在核对论文版本、文件哈希、确切页码、数据组、列名、方法变体及行数值，在定性说明和数字例子均已独立核验时识别两种提取结果。相同输入和审核回执下，新版仅移除数字例子的旧检索缺口，保留八条已核实内容、原检索记录以及其余六项缺口，报告仍为部分结果。245 项定向测试通过，隔离回放零模型调用。 [双提取发布回放](deep-research-evidence/d2-physical-table-companion-publication-20261129.json)

D2 原始 3DGS 的两条退回均把作者建议未来探索的压缩方法写成了论文未实施的断言。新增比较预检，将此类断言送入现有的定向事实修订，保留所引方法步骤、设置和有边界的成本说明。保存输入回放先进入修订，再安排最终整答审核。复用前次审核的 8,494 输入 Token 作为离线模拟计数时，实际生成了两份修订请求，分别为 12,432、12,447 字节。无可用计数时，保守预算仍拦截请求并安排最终审核。313 项定向测试通过。未调用模型，未核验新的修订答案，原 D2 实测结果仍为部分。 [未来工作边界与修订预算回放](deep-research-evidence/d2-future-work-scope-repair-admission-20261129.json)

使用同一保存输入继续 D2，只真实修订和审核两条原始 3DGS 表述。真实输入计数为 8,494 Token，修订请求与预检的 12,432 字节输入完全一致。新增两次 Terra 生成，共 6,755 Token。核验脚本一度在发请求前因参数签名报错，随后从同一账本接续，修订次序未重发。训练与成本条目通过独立审核，原 PDF 第 8 页可核对每 1,000 次迭代引入一个频带、总计四个频带。表示条目把 α 写成透明度，已拒绝。原 PDF 第 2 页写的是不透明度，原修订请求中缺少这段明确定义。隔离账本保留八条原已通过内容并新增一条已核验条目，尚未通过整答审核或发布。 [定向真实核验](deep-research-evidence/d2-targeted-future-work-repair-live-20261129.json)

D2 参数定义修订。单论文表示条目已引用、且由同一版本全文直接定义的不透明度，优先保留对应原文。使用上次保存的原始比较输入回放，在同一预算计数夹具下，修订请求恢复第 2 页的 α 定义，同时保留第 4 页的视角相关外观、第 8 页的四频带训练说明。请求由 12,432 字节降到 12,396 字节，输出上限不变。180 项定向测试通过。承接真实账本已使用的 16 次生成和 76,162 Token 后，原预算仅剩两次生成，无法同时容纳修订、独立审核和整答审核。单条追测预检因此拦截，未发请求，术语修订尚未经真实核验。 [修订证据回放](deep-research-evidence/d2-local-parameter-definition-repair-replay-20261129.json)

核对 D2 原始修订回执后，确认模型把 opacity 写成了“透明度”，并仅引用参数列表，没有引用给出定义的第 2 页。新任务的比较修订把该目标与自身定义引文直接绑定。离线回放拒绝了原回执的术语反转，以及术语正确但漏引定义的变体；术语和引文均正确的变体进入独立核验请求，显示原文定义。修订请求从 12,396 增至 12,453 字节，输出上限未变。809 项比较、修订和图流程测试通过。本次未调用真实模型，原账本的调用上限及发布要求继续生效。 [术语和引用绑定回放](deep-research-evidence/d2-opacity-binding-verifier-replay-20261129.json)

新版比较任务单批初始事实核验最多容纳五条，仍在发送前按完整引用计算容量。以 D2 已保存的九条事实重放，初始普通事实核验由三批缩为两批，总输入由 62,577 降至 53,727 字节。每条事实仍独立校验，修订核验批大小、范围核验及整答终审的要求保持一致。模拟新运行节省一次调用，但保守地保留原累计 76,162 Token 时，修订可用 5,700 字节，仍不足以容纳至少 8,804 字节的请求。该模拟只核对预算准入，不更改原账本。847 项比较、修订及核验测试通过，真实模型调用为零。 [初始事实核验分批回放](deep-research-evidence/d2-five-fact-review-batches-replay-20261129.json)

D2 的“未来工作”条目由本地规则删除缺乏依据的独立句尾，保留其他文字、条件和原有引用。规则仅适用于所属论文的已核对全文支持后续研究建议、且否定句尾确实可分离的比较事实。有明确未实施证据、其他拒绝项或来源不匹配时沿用既有修订。对原账本 16 次调用、76,162 Token 的保存状态离线回放，候选直接进入独立核验及整答终审的路由，无需修订生成或计数。实际发送一次针对原始 3DGS 第 2、4、11 页及该条陈述的 Terra 核验，3,299 Token，`cmp_1_0` 通过。剩余 `cmp_4_0` 的 PSNR 对比没有区分 LightGaussian 表 1 的原始 3D-GS 行和 A6000 重训星号行。已累计 17 次调用、79,461 Token，缺口仍需修订和独立核验，因此保留最后一槽，未做整答终审或发布。889 项相关离线测试通过。 [本地修订和独立核验回执](deep-research-evidence/d2-local-future-work-verifier-receipt-20261129.json)

D3 冻结四组题从空任务在 3d4248d92 上执行一次，Luna 五次、Terra 一次，共 29,689 Token、96 秒。生成的方案写入训练侧 SfM 描述子、共同预训练纳入准备总时限、逐臂显存加载与释放。结构校验仅因带独立优化步数的共同预训练打断连续准备步骤而终止，未发科学审核。新版允许训练侧共同预训练处在准备总计时窗口内，并保留预训练独立的优化步数上限。同一原始响应离线通过结构检查，两个预算一并保留。科学审核预检分成三批，共 22 项，尚未真实发送。319 项定向回归通过。原失败记录、独立留出与发布判定均按原样保留。 [D3 首次运行与共同预训练预算回放](deep-research-evidence/d3-preparation-memory-and-prefit-window-20261129.json)

D3 从同一份保存的方案继续真实科学审核，新增两次 Terra 生成共 15,078 Token，含此前生成累计 44,767 Token。按冻结 PDF 核对 12 处引文，均匹配原文和版本。十项论文事实及六项设计通过。两项设计仍缺具体 Adam 参数与学习率调度、可复核的渲染及球谐约定，四项原题要求留待后续审核。原修订输入为 37,333 字节，超过 32,000 字节而未发出。新版在确认全部事实通过且锁定其正文和引用后，定向修订仅携带已确认设计缺口的两段原文，方案和原题保持完整。保存回执重放时为 27,902 字节，320 项回归通过；修订、后续复审和整答终审尚未发送，未发布。 [D3 真实科学审核与修订容量回放](deep-research-evidence/d3-prefit-window-scientific-review-and-locked-fact-repair-20261129.json)

D3 按现有回执真实发送一次定向修订，复用十项事实审核，并真实复审设计和原题要求。新增三次 Terra 生成，共 26,275 Token，标准预算下累计 71,042 Token。修订回复只在待解决项中重复列出缺失的训练参数，未编辑方案。两项设计未解决，两项原题要求失败，其中一项明确缺少论文已有消融。冻结 PDF 第 10 页图 8 的克隆与分裂消融题注已在取证账本，未进入当次首稿请求。新增保护在须修订执行步骤时拒绝把仅追加待解决项的回复当作新方案复审。同一真实回复离线回放，原样保存并停止复审，重复读取不发请求；321 项相关回归通过。未进行终审或发布。 [实际修订、复审与无改动回放](deep-research-evidence/d3-diagnosed-repair-no-design-change-20261129.json)

新任务的增密证据规则优先保留与用户所问消融绑定的原论文操作说明，并在同版本相邻页引文可用时保留题注。以冻结 D3 的真实取证回执离线运行生成节点，第 9 页的方法和第 10 页图 8 题注都进入请求，逐条核对了冻结 PDF 的物理页。原 8 条必需证据保留，3 条可选证据仍存账本。输入由 31,824 增至 31,838 字节，低于 32,000 字节上限。原文表述的是分别禁用每种方法并保持其他步骤不变，拟议四组方案及交互估计需要独立表述。322 项相关回归通过，未追加模型调用。实际方案生成、科学终审和发布待验证。 [消融证据输入回放](deep-research-evidence/d3-existing-ablation-input-replay-20261129.json)

共享拟合执行版本 15 把科学复审指出的优化器缺口提前到首稿要求。拟议训练须给出各组参数的数值学习率和调度，若采用 Adam 则明确 β 系数和 ε。与执行版本 14 同用新消融证据回放，原证据配置和共享拟合预算绑定一致，请求由 31,825 增至 31,913 字节。195 项生成、方案结构及发布流水线离线测试通过。实际返回的方案能否满足这些要求仍待验证。

复用已冻结的 D3 取证后只发送首稿生成一次。Terra 结算 13,489 Token，原始草稿引用了第 9、10 页的消融证据，并给出拟议 Adam 学习率、调度、β 和 ε。原始响应因根级 `extra` 和 `analysis.unused` 两个空字符串字段未通过结构校验。版本化兼容仅在编译时忽略这两个固定路径的空字符串，保留原始回执；其余额外字段及非空值继续拒绝。使用同一回执离线编译后四组方案通过结构校验，305 项相关回归通过。科学预检仍拒绝 f5 把原论文操作与证据缺口写成同一事实。单事实修订已离线到达调用边界，实际修订、科学审核、整答终审和发布待执行。 [单次生成与原回执复放](deep-research-evidence/d3-ablation-optimizer-one-generation-20261129.json)

单事实修订路径版本 4 只提供该事实已有的引文和同源候选，其余事实与方案字段由服务端原样保留。D3 的 f5 修订请求从 16,620 降到 3,956 字节，输出上限从 6,144 降到 2,048 Token。Terra 单次修订实际用 1,220 Token，只保留有证据支持的消融操作，四组方案和其他事实一致。科学预检无剩余问题；实际科学验收仍需独立审核。306 项相关测试通过，含跨事实引用及越界改写的拒绝检查。 [定向修订回执](deep-research-evidence/d3-ablation-scoped-fact-repair-20261129.json)

修订稿的三批独立审核请求已离线编译。自动审批因请求要传送未公开的派生方案而在启动命令前拒绝，未创建审核运行或发出远程请求。本地逐项阅读发现，拟议共享预训练与各臂训练声明了数值优化器，但没有定义共同训练损失。渲染器、球谐实现也只要求以后选定和锁版本，还没有可复现的完整定义或已固定的实现。现有结构与事实预检没有核验这类语义缺口，D3 仍未完成。

新增密实验在科学审核前检查共享训练定义。训练准备须创建固定、持久的状态，供共享预训练和各实验臂读取。该状态绑定训练损失、渲染和球谐约定，或绑定不可变版本、执行入口和配置。核对冻结 D3 的真实模型回执，生成输入由 31,913 增至 31,941 字节，12 条引文及其中 10 条必需引文完整保留。原回复仍有既有引用缺口，新预检额外定位到两处训练流程缺少共同定义。只修该定义时，离线请求从 40,577 降到 4,868 字节；同一轮同时修被拦下的事实时为 7,345 字节。使用手写响应夹具通过本地预检，并验证其他事实、引文、分组及非修订参数的保护。315 项定向测试通过。未调用模型，实际修订及独立科学审核尚未验证。 [共享训练定义预检与修订回放](deep-research-evidence/d3-shared-training-recipe-admission-20261129.json)

候选 `6755ade0d` 使用既有 510 个离线基线模块回归，收集 10,755 项，10,747 项通过，8 项跳过，零失败，耗时 427.30 秒。报告已归档，未执行真实模型测试。 [回归结果与报告哈希](deep-research-evidence/d3-shared-training-recipe-admission-20261129.json)

按原设计记录固定题适用范围。历史人工通过只覆盖所列的开发题和源码版本。完整回归、浏览器交互和隔离启动各保留自身的证据范围。

| 案例 | 当前适用证据 | 剩余验收 |
| --- | --- | --- |
| D1 单论文聚焦 | 冻结开发题 D1-v27 经人工原文、指标与研究范围核对通过。 [记录](deep-research-evidence/D1-v27-diagnostic-20261018.json) | 保留历史通过。新单篇材料由 H1 验证。 |
| D2 两论文比较 | 从头运行在标准预算内核验 11 条内容，压缩机制审核通过。隔离续验补齐显存选择分支，六项整答要求通过。新版使用同一建议核验和整答回执，完整报告在隔离工作区交付并重开找回。 [从头运行](deep-research-evidence/d2-mechanism-advice-fresh-real-20261128.json) · [完整交付回放](deep-research-evidence/d2-deployment-review-delivery-replay-20261128.json) | 更新后从头执行的完整交付和 H2 独立留出仍待验收。 |
| D3 四组实验 | 克隆与分裂开发题 `D3-DENSIFICATION-FACTORIAL` 已通过 25 项科学检查与真实整答终审，累计 89,038 Token，9 个引文可逐字定位，保存完整报告并在隔离工作区验证交付和找回。 [该题开发验收](deep-research-evidence/d3-provenance-final-complete-and-delivery-20261128.json) | 该开发题从空运行开始的完整复验和新的 H5 独立验收仍待完成。剪枝与 SH 降阶的原冻结 D3 另见本页首部。 [空运行回执](deep-research-evidence/d3-fresh-ordinal-and-scientific-scope-20261128.json) |
| D4 证据不足 | 原冻结题历史人工审查通过。其部分成果保留一般化边界。 [D4 历史状态](DEEP_RESEARCH_ACCEPTANCE_STATUS_20261015.json) | 保留该题的人工结果，独立内容还须按各留出题重新核对。 |
| D5 计划调整与追问 | 固定开发题通过真实生成、逐项核验与整答核验。134 字子报告用两篇原文解释 FPS 比值的限制。沿用父报告证据，无重新检索。隔离 Java 工作区分别保存父子成果、保留引用并在重启后读回。 [内容及交付验收](deep-research-evidence/d5-speed-explanation-final-audit-20261127.json) | D5 固定开发验收通过。生产切换仍按统一上线验收执行。 |
| D6 中断与发布 | 当前离线回归含突然退出、迟到响应、暂停继续、未知请求与幂等发布。候选 `728309431` 在禁网容器上使用现用研究库的只读副本冷启动。463 个运行、12,562 条调用、504 条操作、304 个发布和 304 条发布队列记录的内容哈希逐表保持一致。通过 API 重开 D2、H3 及原 H4，原 H4 保持未知且仅允许取消。 [隔离恢复记录](deep-research-evidence/composite-revision-isolated-recovery-20261125.json) | 发布切换时仍需复核现用任务与数据。 |
| H1 新论文单篇 | GSC、UnsuperPoint v1、COTR v2、Efficient LoFTR 和 PointPillars 的首次内容核对未通过。PointPillars 已核验简要编码流程，两版整机速度和分类精度取舍未进入正文。 [Efficient LoFTR 首次执行](deep-research-evidence/efficient-loftr-h1-first-frozen-20261128.json) · [PointPillars 首次执行](deep-research-evidence/pointpillars-h1-first-frozen-20261128.json) | 已离线验证同页续读、含单位的直接引文和标题前缀中的会议版次。用新冻结题验证完整生成、语义核验及交付。 |
| H2 新多论文 | [H2-ADAPT 定义](DEEP_RESEARCH_ADAPTATION_COMPARISON_HOLDOUT_20261112.json)已执行一次，十条候选均未通过事实核验。 [执行记录](deep-research-evidence/adaptation-comparison-h2-first-real-20261125.json) | 使用开发题验证比较目标与来源配置对齐后，安排新的冻结留出题。 |
| H3 外部补查 | DuoAttention 同题开发复测通过内容及隔离工作区交付。新留出的 DMC v1 从空任务取得指定全文，科学机制与原文引用通过首次核验，来源标注的独立检查错误地保留一个缺口。DMC 的新版真实终审覆盖全部义务，沿用该审核回执通过完整发布与隔离工作区交付。 [DuoAttention 开发验收](deep-research-evidence/duoattention-h3-development-complete-and-handoff-20261128.json) · [DMC 首次执行与审核回放](deep-research-evidence/dmc-h3-first-and-pinned-access-replay-20261128.json) · [DMC 开发复测](deep-research-evidence/dmc-h3-real-audit-publication-and-handoff-20261128.json) | 保留两次独立首次结果。独立全链路验收仍需新的冻结题。 |
| H4 冲突或版本差异 | LoRA 的未确认调用保持冻结。KIVI 首次执行未发布报告，QuaRot 保存部分报告。AWQ v7 报告的 12 个数值与版本标签经人工复核正确，共同结论曾扩展设置范围。新版回放拦下超范围结论，保留 12 个单元格和两版在指定设置下的排序。 [KIVI 实测](deep-research-evidence/kivi-version-h4-first-real-20261126.json) · [QuaRot 实测](deep-research-evidence/quarot-version-h4-first-real-20261126.json) · [AWQ 设置范围回放](deep-research-evidence/awq-requested-common-setting-offline-replay-20261128.json) | 验证真实报告的最终科学核验与交付。独立验收需要新的冻结题，AWQ 回放按开发证据计。 |
| H5 新实验切入点 | [H5-DORA-FACTORIAL 定义](DEEP_RESEARCH_DORA_FACTORIAL_HOLDOUT_20261112.json)首次回复未通过方案约束，未发布。 | 修复方案中的状态、配对、预算及测量逻辑，再验收新四组方案。 |
| H6 外部失败或预算耗尽 | 5 条冻结故障链在最新候选源码上再次通过，覆盖 503、全文超限、搜索预算、私网地址及重定向。连同 DeepSeek Search、外部故障和未知请求恢复共 31 项通过。 [首次验收](deep-research-evidence/h6-fault-chain-first-20261112.json) · [当前版本复验](deep-research-evidence/research-release-fault-regression-20261125.json) | 已有工程验收证据。外部真实获取和真实费用在相应真实案例计入。 |

D6 补充验证使用本轮真实 D2 代理故障留下的运行库和检查点副本，分别在两个 Python 进程中执行启动恢复并调用正式研究路由。首次启动保留 9 条已核验论断、29 条来源记录和全部 51 行调用账本，恢复请求返回 409。取消只更新一次运行版本，第二次启动仍返回同一取消回执，并拒绝恢复和派生。未知调用保留 30,641 Token 预留值，未生成报告，未写发布队列，未发送模型请求。来源权限使用冻结的材料归属夹具。 [真实 D2 隔离恢复记录](deep-research-evidence/d6-d2-live-proxy-unknown-restart-20261128.json)

暂停时仍在途的调用现在也会阻止新一轮执行。状态读取和恢复入口使用同一查询，更新执行轮次前在数据库事务内再核验一次。调用结果迟到但已确认后，仍可由用户主动恢复。运行中断、迟到回执、恢复和端到端检查共 116 项通过，路由回执及状态读取另有 21 项通过。

真实 Java 权限接口与 Python 恢复流程已在隔离的 H2 和 SQLite 上联测。旧默认配置下，移除材料返回成功，但立即强制结束 Java 后，重启读回了旧的材料列表。修复将默认 H2 写入延迟设为 0。重新打包后，材料移除响应约 78 毫秒即强制结束 Java，重启后来源仍不可见。加回相同材料后，来源恢复可见，状态未知的调用仍阻止继续执行。Java 定向回归 59 项通过，未调用模型。现用部署仍须在切换时核对实际 JDBC 配置和授权行为。 [隔离材料权限验收](deep-research-evidence/d6-java-scope-durability-20261128.json)

H1 UnsuperPoint v1 使用冻结的任务内材料，首次运行 10 次生成共 41,388 Token、图运行计时 69 秒，无外部检索。第 6 页包含 8×8 小格的引文已经取得，但修订追加该数值时沿用了不含数值的原引用，因此事实核验拒绝了改动。另一条修订把首稿中二维联合分布的限制改成局部区域限制。最终审核接受了退回的正文，应用标记为完整，独立评审依照冻结标准判为未通过。 [冻结题目与原文](DEEP_RESEARCH_UNSUPERPOINT_EXPLANATION_HOLDOUT_20261128.json) · [首次运行判定](deep-research-evidence/unsuperpoint-h1-first-frozen-20261128.json)

新建的单论文、仅任务内材料核查中，具体缺口存在对应结论时，修订只改对应结论。对修订新增的尺寸，同一来源、版本、页码及原文片段中已有相邻且唯一的逐字引文时，可将该引文送入正常核验。原回执离线回放保留了二维联合分布的限制说明，8×8 通过数字校验进入待语义核验，8×9 仍被拒绝。159 项定向回归通过，无模型调用，本次没有生成新报告。原独立判定保持未通过，该题已转为开发样本。 [离线修订回放](deep-research-evidence/unsuperpoint-h1-scoped-repair-20261128.json)

候选 `3815d77a5` 沿用 UnsuperPoint 首次取证、首稿核验和原整答缺口，在独立 SQLite 库中只执行一次改写、一次事实核验和一次整答审核。3 次 Terra 生成新增 13,594 Token，计入沿用步骤共 40,972 Token。新报告明确了 8×8 小格与 0–1 等距参考序列，二维联合分布的限制逐字保留。正文 217 字符，4 处引用均与冻结 PDF 原文匹配。系统保存完整报告并写入隔离发布队列。原稿已核对的横坐标边界峰值下降仍未出现在改写后的正文，未向工作区交付，保留首次独立未通过。 [真实定向复验](deep-research-evidence/unsuperpoint-h1-scoped-repair-live-20261128.json)

新建的单篇任务内核查如缺少已核验段落中的过程解释，修订改为在唯一原文锚点插入补充文字。服务端保留原段落、按插入后的正文校验共享字数预算，并重新审核事实和整答。通过正式核验节点的离线回放保住了横坐标边界峰值下降及原有限制，同时保留了 8×8 尺寸和 0–1 参考序列的新增说明。修订请求从 11,238 降至 9,710 字节，190 项定向回归通过。本轮零模型调用，未产生新报告。 [原结论保留回放](deep-research-evidence/unsuperpoint-preserve-verified-observation-20261128.json)

候选 `e853b6afa` 的一次实际插入请求找到了正确的两个位置，但返回 65 个新增字符，可用额度为 53。服务端拒绝超长修订，保留原稿与部分状态，没有花费额外核验请求。新增 1 次 Terra 调用、2,874 Token。新版请求直接给出已扣除原文后的新增字符预算，额度为零时提前结束。以预算内的手工响应离线复现，原正文逐字保留，新增解释进入待语义核验。192 项定向回归通过。 [实际回执与新增字数回放](deep-research-evidence/unsuperpoint-insertion-allowance-20261128.json)

候选 `1a7e6bdfe` 使用同一开发样本验证新增额度。模型在 53 字符额度内插入 26 字符，说明 0–1 等距参考值，保留峰值下降和二维联合分布限制。3 次新调用共 13,082 Token，含沿用步骤共 40,460 Token。事实与整答审核通过，正文的 3 处引用与冻结 PDF 第 6、7 页一致。原样报告在隔离工作区生成一条消息及两份成果，重复交付无副本，编辑与原稿在 Java 重启后都可找回，其他任务不能读取原文和研究。交付未调用模型。正文仍缺 8×8 小格尺寸，首次独立判定保持未通过。 [真实复验和交付证据](deep-research-evidence/unsuperpoint-insertion-allowance-live-delivery-20261128.json)

COTR v2 查重覆盖 500 个运行、195 个任务和 19,825 项索引字段，无先前使用记录。首次从空隔离任务运行产生 6 次生成、20,737 Token，图运行计时 71 秒。首稿 3 处引用均与第 4 页原文匹配，明确包含每步放大 2 倍、四步这两个设置。数值检查未识别英文倍率和带连字符的步数写法；首稿中的「两张图」和「同一个网络」也被标作缺少数字依据。修订沿用英文拼写后到达语义核验，但审核说明中的中文数值仍在来源绑定处被拒绝。此次没有通过核验的正文，独立验收未通过，没有重试。 [COTR 冻结题](DEEP_RESEARCH_COTR_EXPLANATION_HOLDOUT_20261128.json) · [首次运行与拒绝原因](deep-research-evidence/cotr-h1-first-frozen-20261128.json)

单篇任务内证据核验的数值规则升级后，COTR 首稿通过数字预检，旧修订使用首次运行已保存的审核回复通过来源绑定。错写倍率、错写步数、对调倍率与步数、错写图像数和错写网络数共五种反例均在语义审核前被拒绝。此回放无新增模型调用，COTR 的首次结果仍为未通过，后续独立验收使用新冻结题。 [双语数字离线回放](deep-research-evidence/cotr-h1-bilingual-quantity-replay-20261128.json)

Efficient LoFTR 的独立首次运行完成 8 次模型生成，消耗 30,623 Token，图运行计时 58 秒。应用取回了明确报告倍率的摘要片段和标明 ScanNet、RTX 3090、输入分辨率的实验片段。正文生成输入未选入倍率和 GPU 的直接引文，首稿把相邻上下文中的倍率绑到了另一段摘要。修订中的会议版年份又被当成实验数值。隔离应用仅保存部分报告，粗匹配的新手解释仍简略，细匹配两步通过，提速条件缺失。未重试，未计入独立验收通过。 [冻结题](DEEP_RESEARCH_EFFICIENT_LOFTR_EXPLANATION_HOLDOUT_20261128.json) · [首次运行回执](deep-research-evidence/efficient-loftr-h1-first-frozen-20261128.json)

用 Efficient LoFTR 的原始证据离线执行生产写作节点并在模型调用前截获请求。新版输入包含第 1 页明确标注优化版的倍率、第 6 页的测时设备与输入分辨率、第 4 页的粗匹配计算依据和第 5 页的细匹配两阶段，输入从 23,842 降至 23,794 字节。一组旧的细匹配上下文仍因配额未完整放入，描述两个阶段的直接引文已入选。已引用来源的会议版标签和 PDF 中与后续词黏连的分辨率通过预检。错倍率、只引同页邻段、错年份和误用年份作为图像数量仍被拒绝。本次没有新模型生成、语义终审或发布，原独立验收结果保留。 [写作输入与数值预检回放](deep-research-evidence/efficient-loftr-h1-direct-citations-replay-20261128.json)

PointPillars 首次运行使用 9 次模型生成、42,108 Token，图运行计时 80 秒，保存为部分结果。写作已收到含 62 Hz 的直接引文和速度表头，速度论断引用了缺少表头的行片段，因而未通过审核。第 7 页第二个已读片段在引入 105 Hz 的段落中途结束，未读到随后关于增大柱格与分类精度变化的说明。修订中作为标题前缀的 CVPR 2019 被当成实验数值，另一条修订以局部引文推断论文未说明精度变化。原判保留，未重试，未执行工作区交付。 [冻结题](DEEP_RESEARCH_POINTPILLARS_EXPLANATION_HOLDOUT_20261128.json) · [首次运行回执](deep-research-evidence/pointpillars-h1-first-frozen-20261128.json)

用原 PDF 离线重走获取、读取、原文提取和写作输入。新版补读第 7 页偏移 3000 的片段，并将常规版 62 Hz、加速版 105 Hz、测速硬件、柱格与分类精度变化、第 4 页二维伪图像的计算依据放进 23,963 字节的写作输入。历史修订中的已引用会议版次和手写速度主张具备进入语义核验的资格，错测速值、错年份和把年份当成样本数三种反例在预检中被拒绝。新增模型调用和发布均为零，历史首次判定保留。 [续读和写作输入回放](deep-research-evidence/pointpillars-h1-runtime-continuation-replay-20261128.json)

各真实案例仍按六项适用维度分别达到 4 分，关键结论逐条核对原文、数值、单位和条件，记录实际用量、外部调用与可得费用。现有成果的保存、编辑、找回与跨论文跳转已分别复验。完整真实报告的生成与补查仍开放。GitHub PR #1 仍为草稿，现用服务没有切换。 [原设计](DEEP_RESEARCH_DESIGN_20261012.md#19-验收案例指标与证据) · [独立案例索引](DEEP_RESEARCH_NEXT_HOLDOUTS_20261112.json)

DuoAttention v1 的冻结前检查覆盖 500 条运行、19,825 个索引字段及 195 个任务，未发现该论文或应用来源缓存。候选 `54dd82634` 单次执行，真实发现和全文下载各一次，12 次模型生成结算 51,737 Token，图运行计时 75 秒。隔离生成的部分报告正文为 203 字，逐条核对通过 7 处引文。报告解释了门控混合与两类头的缓存内容，未交代门控训练的稀疏约束和部署分类阈值。相应段落已取得，但初次生成请求缺少这两条证据。修改 `266a76a9c` 后，原回执回放在 23,853 字节内保留这两条冻结证据，初次综合已使用且进入最终报告的四条不同引文也仍在输入中。84 项定向回归通过。此回放未重新生成报告或改判首次独立验收。 [独立预检](deep-research-evidence/duoattention-external-holdout-preflight-20261128.json) · [真实运行与原文核对](deep-research-evidence/duoattention-h3-first-and-head-identification-replay-20261128.json)

候选 `fc31efcb0` 沿用原始规划与全文证据执行开发复测。第一次定向运行的本地核验上限拦住了缓存结论的独立检查。续跑沿用已结算且请求身份相同的首个核验结果，仅发出剩余事实核验和整答审查。两段共新增 5 次模型生成、23,763 Token；计入沿用的规划和取证后为 39,365 Token。186 字的报告覆盖数据来源、门控训练约束、按阈值区分两类头及推理缓存，最终状态为完整，6 处引用逐条匹配所下载的 v1 原文。原样将此报告交付隔离 Java 工作区，得到一条回复和两条成果记录。重复分发未增加成果，跨任务取文件被拒绝，重启后按原版本重新打开并下载同一 PDF。此轮使用已取得的材料和同一题目，因此计开发验证。 [开发复测与隔离交付](deep-research-evidence/duoattention-h3-development-complete-and-handoff-20261128.json)

DMC v1 独立预检未在现用 500 条运行、19,825 项索引字段、195 个任务或来源缓存发现该论文。候选 `9de709d3c` 从空任务单次运行，实际发现和全文下载各一次，16 页 PDF 哈希与评审件一致。12 次模型生成结算 50,793 Token，图运行计时 69 秒。224 字报告的两条机制论断经核验，键决定追加或合并、查询给出权重，合并时对末项和新键值做加权平均；两处引用均在第 3 页。报告已显示全文片段标注，单项终审却因其只允许正文绑定而留下一项来源说明缺口，首次结果为部分报告。修复 `9360b0f1b` 只给明确要求注明访问范围并引用固定版本方法的检查开放该来源标注。该检查须同时绑定同一条已核验正文及其指定版本有页码的全文引文。用保持原报告不变的审核夹具回放，正确版本通过且无缺口，改成另一版本仍被拒绝。117 项定向回归通过，无追加模型调用，首次独立结果未改判。 [冻结定义](DEEP_RESEARCH_DMC_EXTERNAL_HOLDOUT_20261128.json) · [首次运行与审核回放](deep-research-evidence/dmc-h3-first-and-pinned-access-replay-20261128.json)

DMC 的开发复测只追加一次 OpenAI Terra 终审，沿用两条已核验结论及原证据。新增 6,244 Token（输入 5,602、输出 642），约 11 秒，无新增联网检索。终审确认同一条结论同时绑定 v1 方法引文和“全文片段”标注。此时发布仍误保留历史取证缺口，原因是发布重新核对时仅使用诊断行，未带入原计划的版本约束和已经校验的展示信息。修复后离线重放同一终审结果，224 字报告发布为完整，替换成 v2 的反例保持部分状态。182 项回归通过。随后在隔离工作区验证一条回复和两件成果、第 3 页引文可下载原版本 PDF、其他任务无法访问、重复分发幂等及 Java 重启后可找回。首次独立结果继续保留。 [真实审核、发布回放和交付](deep-research-evidence/dmc-h3-real-audit-publication-and-handoff-20261128.json)

KIVI 冻结时分别取得 arXiv v1/v2 完整 PDF，核对文件哈希、版本标记及第 7/8 页表 3。按版本编号、标题和两份文件哈希只读扫描 463 个研究载荷、14,738 个索引字段、外部来源缓存与 169 个任务，均无匹配。提交驱动预览使用两份论文、仅任务材料和标准预算，评审数据留在应用外。 [KIVI 冻结预检](deep-research-evidence/kivi-version-holdout-preflight-20261125.json)

冻结后在专用任务中导入两版 PDF，应用解析状态均就绪，索引为 77 和 94 个正文片段。任务文件接口返回的字节哈希与冻结文件一致，其他任务请求这两个文件均返回 404。专用任务的研究运行数为零，未请求 AI 概览或模型调用。独立验收仍待正式提交。 [KIVI 本地材料验证](deep-research-evidence/kivi-version-local-preparation-20261125.json)

通过现用 Java 工作区 API 分别重开 H1、D2-v49 和 H3-PagedAttention 三个真实生成的既有成果。每个工作区连续读取两次结果相同，机器版和可编辑版的 ID、文档正文及来源数组逐项与保存回执一致。只读复验未写入工作区或触发模型。当前前端相关组件与交互模型 84 项、Java 工作区研究控制器及来源投影 69 项定向测试通过。浏览器端交互及科学质量仍按各自证据范围核对。 [真实成果重新读取](deep-research-evidence/research-real-report-workspace-reopen-20261125.json)

用前端生产构建和现用 Java 只读接口打开 SnapKV 既有报告。Chromium 核对了引用弹窗原文，点击后第 7 页实际渲染在视口，取回的 PDF 哈希与验收件一致。只读检查前后的工作区数据完全一致，无写请求和模型调用。 [浏览器复验](deep-research-evidence/research-real-report-workspace-reopen-20261125.json)

由 SnapKV 报告已发布的主张解析原文证据，经现用工作区的来源文件 API 读回精确版本 PDF。返回的 18 页文件与独立评审件哈希一致，引用定位为第 7 页，读取前后工作区相同。此次验证覆盖真实报告的外部 PDF 交付及引用定位。 [原文文件读取证据](deep-research-evidence/research-real-report-workspace-reopen-20261125.json)

2026-11-26，候选 `728309431` 提交一次 D2-v50，14 次模型调用、70,345 Token、174 秒，未联网。报告已保存机器版和最新版，原服务及历史记录已核对恢复。原始 3DGS 表示声明附带球谐颜色，却漏引生成请求已经给出的两段相关原文，因此该栏未通过核验。规划同时要求分别列两篇的存储、画质和速度，又保留用户指定的唯一同表数字示例，分栏生成的额外数字被硬检查拒绝。完整比较未达标。 [候选载入记录](deep-research-evidence/d3-shared-comparison-mechanism-candidate-load-20261125.json) · [v50 实测](deep-research-evidence/baseline-comparison-v50-real-20261126.json)

重放 v50 的实际规划响应与修复输入时，旧版首批修复取证需要 14,774 字节，超出 12,753 字节上限，因此没有发起修复。新版规划保留五项原始任务，将多余的逐篇指标罗列改为定性比较。新版按实际批次核算预算，首批修复请求使用 15,659 字节，低于 15,825 字节上限，优先处理原始 3DGS 表示并包含支持球谐颜色的原文 E3。重放在发送前停止，真实输出质量仍待复测。 [离线重放](deep-research-evidence/d2-v50-planning-and-repair-replay-20261126.json)

候选 `00113568b` 通过 9,984 项全量离线回归，保留上一版全部 9,983 个用例。D2-v51 单次真实验证使用 16 次模型调用、75,578 Token、162 秒。首批修复收到响应，部分报告保存了六条已核验主张，包括两篇的表示机制、同表数字对照和先实测峰值显存再选择的建议。原始 3DGS 栏仅解释了协方差表示，未覆盖球谐颜色。速度单栏仍列出了另一组 FPS，跨论文测量口径仍缺；后续修复批需要 13,315 字节，剩余上限为 11,862 字节。全答核验因 `answer_scope` 无效而拒绝按完整答案发布。运行终态、机器版和最新版已保存，原服务及全部任务、运行和调用记录已核对恢复。 [全量离线回归](deep-research-evidence/comparison-single-example-repair-20261126.json) · [候选载入](deep-research-evidence/comparison-single-example-repair-candidate-load-20261126.json) · [真实复测](deep-research-evidence/baseline-comparison-v51-real-20261126.json)

用 v51 的实际规划回复与速度栏结论重放，发现旧规则遗漏「FPS 为 237」的表达。新版拒绝该栏额外的帧率数字，并将规划中的逐篇速度指标清单改为各自测量方法和跨论文可比性，保留所有目标和原有可比性检查。用已完成的首批修订及实际剩余上限重放，旧版在 11,862 字节上限内仍需 13,315 字节。新版先将其中两项组为 11,671 字节的请求，余下一项保留，已完成批次及证据权限保留。回放使用沙箱检查点，在调用前停止。真实速度说明能否发布仍待验证。 [离线回放](deep-research-evidence/d2-v51-scope-and-budget-replay-20261126.json)

v51 的整答审核响应正常结束，但将整题标为已覆盖，未绑定任何已接受的正文。新版审核明确要求每条「已覆盖」判断都绑定成稿字段，包括整题检查。将该真实响应重放后，整题检查定位为 `unbound_covered_check`，保留其余六条审核响应，最终状态依旧为 `invalid_response`。全答发布继续受限。定向测试同时验证显式缺失可保留为缺口，不需反复请求审核。此次无新增模型调用。 [整答审核重放](deep-research-evidence/d2-v51-coverage-bindings-replay-20261126.json)

候选 `07d5eb645` 的 9,990 项全量离线测试通过，保留上一版 9,984 个用例。D2-v52 用 13 次模型调用、66,987 Token、149 秒生成部分报告。新版拦截两条示例外的帧率主张，原始 3DGS 的球谐颜色和同表对照已保存。整答审核完成，发布检查仍标出跨论文速度结论缺失。LightGaussian 机制草稿因数值不匹配被拒。首批修复需要 8,816 字节，超过 7,713 字节上限，无修复调用。 [全量离线回归](deep-research-evidence/comparison-speed-and-audit-binding-20261126.json) · [D2-v52 实测](deep-research-evidence/baseline-comparison-v52-real-20261126.json)

使用同一份 D2-v52 回执和原 7,713 字节上限，重现旧调度器的预检失败。四个目标逐一测得 7,661、7,706、7,472 和超过 10,000 字节。新版按论文分组，组内请求超限时逐项预检，保存三项可处理的请求顺序及余下目标。回放截住首条 7,661 字节的请求，未联系模型服务。后续请求仍按当时的余量检查，修订通过证据核验后才可计入原任务覆盖。该回放证明首批可发出，D2 的真实报告仍待验收。 [修订预检回放](deep-research-evidence/d2-v52-repair-admission-replay-20261126.json)

用 D2-v52 的原始综合阶段响应复现另一处缺口。跨论文帧率边界原本因一条“未明确说明”的 GPU 占位项没有引文被隔离。新版去掉这个占位项，保留 LightGaussian 的 NVIDIA A6000 原文证据和两篇论文对比所用的三条引文。实际硬件断言仍须附本论文的证据，挂错论文的引文仍会被隔离。回放复用三份原始阶段响应，未调用模型。帧率边界现可进入独立核验，最终报告仍待实测。 [帧率边界回放](deep-research-evidence/d2-v52-cross-paper-boundary-replay-20261126.json)

候选 `f5ef1a995` 完整离线回归通过 10,000 项，保留了上一版全部 9,996 项。在同一次服务切换中依次执行 D2-v53 与 Quest 首次验收，两个任务分别保存原始回执。D2 使用 16 次模型调用、73,856 Token、148 秒并发布部分报告。两批修订实际发出，第三批需要 10,053 字节，当时还允许 6,760 字节。跨论文速度问题已在计划问题与验收标准中出现，但角色摘录只有“渲染速度”，本次未附论文主体绑定，速度结论进入终审后收到无效审核响应。Quest 使用 11 次模型调用、47,904 Token、100 秒，走完指定版本发现和无缓存全文获取，答案完整性仍未通过。两次运行均未自动重试。原服务恢复并验证历史记录哈希。 [全量离线回归](deep-research-evidence/d2-repair-boundary-full-20261126.json) · [D2 实测](deep-research-evidence/baseline-comparison-v53-real-20261126.json) · [Quest 实测](deep-research-evidence/academic-quest-h3-first-real-20261126.json)

以两份真实回执重放生成前的输入。D2 按原问题和各目标的检查标准恢复跨论文语义，帧率目标绑定 `P1` 与 `P2`，原有目标及其检查标准保持一致。Quest 的证据池已有第 6 页关于不丢弃缓存的直接说明，但旧请求未纳入该段。新版在同一阅读目标中纳入第 4 页按需加载与第 6 页缓存保留两段原文，请求为 23,831 字节，低于原有上限。回放在模型调用前结束，两个案例的最终内容仍待核验。 [真实回执回放](deep-research-evidence/d2-quest-evidence-binding-replay-20261126.json)

D2-v53 的终审回执还复现了观察项编号抄错。审核引文、事实判断和证据路径保持原样，仅在离线回放中把请求与响应统一为短编号 `O1` 后，单项硬件事实通过原核验器。新版请求使用短编号，接收时严格匹配，再恢复服务器保存的完整观察项身份。事实与推导关系仍分别核验。前一次全量回归共通过 10,003 项，唯一失败来自一条仍将新版外部阅读版本判作无效的旧断言，现已调整为核对当前支持版本和下一未支持版本。 [观察项回放](deep-research-evidence/d2-v53-observation-id-replay-20261126.json)

`c6de0d103` 的全量离线回归通过 10,006 项，覆盖上一轮的全部 10,004 项。D2-v54 与 D3-v8 使用同一候选，单次提交后分别保存回执，再恢复原服务并核对历史记录。D2 本地监控遇到旧版本断言，随后按原运行 ID 恢复只读观察。5 次调用、18,777 Token、73 秒，综合生成请求尚未发出。真实回执回放把该阶段的必要输入从 24,169 字节减至 23,858 字节，保留两篇论文的 10 条必要证据、14 个前提包及 24,000 字节上限。D3 调用 7 次、35,791 Token、93 秒，原始结构响应显示克隆步骤的 36 条创建记录触发 `maxItems`。两题均未产出验收报告。 [全量回归](deep-research-evidence/d2-quest-observation-alias-full-20261126.json) · [D2 实测](deep-research-evidence/baseline-comparison-v54-real-20261126.json) · [D3 实测](deep-research-evidence/d3-factorial-v8-real-20261126.json)

同一候选服务随后提交一次独立 KIVI 版本差异题，两例均只使用任务材料。KIVI 用 8 次模型调用、29,787 Token、62 秒，限字草稿阶段返回 `invalid_synthesis_response`，无报告。核对两版PDF的表 3 后，确认初稿混用了 v1 的表 1、误称 v1 表 3 缺少 GSM8K 和若干 2 位行。两例均未重试。常规恢复检查因 KIVI 专用任务已有旧记录而停止，经核对仅该旧任务和新建 D2 任务发生本轮预期变化，原服务已恢复，恢复前后的任务、运行与调用快照一致。 [KIVI 实测](deep-research-evidence/kivi-version-h4-first-real-20261126.json) · [窗口恢复](deep-research-evidence/comparison-kivi-window-restoration-20261126.json)

用同一 KIVI 回执重建生产写作请求。新版在核对单个明确表号时，按原文表注、版本、表标识和已核实物理页保留候选证据，将已识别的其他表格排除。旧请求包含 v1 表 1 的 66.48，新请求移除该值，保留两版表 3 的对应片段和 v2 的 4 位结果。部分表格列映射仍未核验，定位信息仅用于选证，独立数值核验继续适用。回放在发出请求前停止，原 KIVI 留出题保持首次结果，后续以新材料验证。 [表号范围回放](deep-research-evidence/kivi-named-table-synthesis-replay-20261126.json)

从本机 GROBID 重新提取两份冻结 PDF 的坐标。新版按 PDF 原页横线确认跨行的模型分组，逐项核对物理列、原标注配置和 TEI 完整行。v1 第 7 页表 3 得到 19 条已核验记录，v2 第 8 页得到 32 条；Llama-2-13B 的共用两组配置和后版新增两组 4 位配置均与原表一致。跨行融合、无法逐项核对的内容保留为未核验原文。两版的表号、页码及结构化记录在生产解析、分块和证据校验入口均保持一致。34 项 PDF 表格定向测试通过，无模型调用。既有 KIVI 独立运行记录保持首次结果。 [PDF 解析回放](deep-research-evidence/kivi-model-groups-pdf-replay-20261126.json)

重放 KIVI 的两段真实响应确认，初稿可见长度为 555 字，编辑响应结构有效，但成稿仍有 471 字，超出 400 字要求。新版在范围说明及排版开销能在半数额度内保留时，优先固定范围说明并为其余正文分配实测预算。开销超过一半时仍联合编辑。KIVI 回放中两段普通正文可用 246 字，模拟编辑后的成稿为 363 字，引用、目标身份和原范围说明一致，仍为待核验草稿。97 项定向测试通过，无新增模型调用。 [限字回放](deep-research-evidence/kivi-reserved-scope-budget-replay-20261126.json)

新独立 H4 使用 QuaRot v1 与 v2 的表 2，核对 Llama‑2 13B、70B 的零样本平均准确率和 ARC-Challenge 结果，以及两版表注对精度的描述。评审材料取自 arXiv 的固定版本。按论文编号、标题和两份文件哈希检查 467 个历史运行、16,147 项本地索引字段、外部缓存及 173 个任务，未发现使用记录。提交预检仅包含问题、两份文件 ID、任务材料范围与标准运行预算。此次未导入文档、未调用模型，独立验收信用仍为零。 [冻结定义](DEEP_RESEARCH_QUAROT_VERSION_HOLDOUT_20261126.json) · [预检证据](deep-research-evidence/quarot-version-holdout-preflight-20261126.json)

候选 `099561049` 通过 9,996 项全量离线测试，保留此前全部 9,990 个用例。QuaRot 在该候选首次单次执行，13 次模型调用、67,302 Token、158 秒。首次限字编辑只返回两条可编辑正文，运行通过长度关卡并进入事实核验。最终保存 120 字的部分报告，v1 表 2 的 8 个所问数值与原文一致。v2 第 8 页表 2 的部分片段被索引为表 1，草稿转用了附录 A.7，错误版本范围没有通过核验。报告缺少 v2 表 2、版本一致性和表注差异，独立验收未通过。原服务与任务、运行和调用记录已核对恢复，未自动重试。 [全量离线回归](deep-research-evidence/named-table-model-groups-and-compaction-20261126.json) · [QuaRot 实测](deep-research-evidence/quarot-version-h4-first-real-20261126.json)

用 QuaRot v2 的原始 PDF 与本机 GROBID 重放第 8 页，确认 TEI 将表 2 表注、合并的数据行和图表文字装入同一个表 1 区域。新版根据独立绘制的表注和横线拆开区域，以列位置及源模型分组核对原始完整数值元组。表 2 获得独立编号和 6 条已核验行，验收所需的 8 个数值经分块及指定表号选证均可读回，图表文字留在原页正文。两版 KIVI 表 3 的已核验行数复查仍为 19 和 32。39 项定向检查通过，无新增模型调用，既有 QuaRot 留出题仍保留首次结果。 [同页多表回放](deep-research-evidence/quarot-fused-table-parser-replay-20261126.json)

用当前前端的生产构建在 1366×768、1024×700 两种视口分别打开实际保存的 SnapKV 成果。点击正文引用可展开原文，并跳到正确版本 PDF 第 7 页。关闭预览返回报告，刷新后可再次从任务打开。浏览器读取现有本机 API 的实际报告和 PDF，两份响应的论文哈希都与评审件一致。工作区前后保持一致，零写入、零模型调用。此项验收覆盖既有报告的阅读与找回。 [真实报告浏览器验证](deep-research-evidence/snapkv-browser-citation-20261125.json)

将实际保存的 SnapKV 工作区复制到独立 Java/H2 服务，用浏览器编辑并保存报告副本。新浏览器重开后显示补记，第 7 页引用、来源与运行绑定保持一致，原正文保存在历史版本中，研究原稿始终一致。重启隔离服务后读取结果逐项一致，现用工作区字节未变。本次只写隔离副本一次，未调用模型。 [真实成果编辑与持久化验证](deep-research-evidence/snapkv-browser-edit-persistence-20261125.json)

补查 D5-v15 的父子回执确认，v49 父报告使用比较规划版本 6、联合比较版本 16、跨论文边界版本 2 和事实审核版本 4。D5-v15 在恢复后的现用服务上创建，前三项为 0、事实审核为版本 3，实际走了通用生成链路。材料和来源策略相同。离线用 v49 服务配置检查时，D5 满足进入结构化比较路径的条件。后续需在启用同组比较配置的候选服务上验证真实追问，再判断是否还需改动比较推理。未修改已完成的父子记录。 [模式核对](deep-research-evidence/d5-comparison-profile-audit-20261125.json)

D5-v16 在同组比较配置的候选服务单次提交，沿用 v49 父报告和 43 条证据。9 次模型调用、44,936 Token、64 秒；双论文阶段及联合阶段均编译出待核验草稿，随后限字压缩未形成有效输出，未发布子报告。父报告与父运行保持完整，原服务已恢复。初始计划回执显示系统把父问题的数字示例重新补成了当轮义务。修复后，仅从当前追问及其补充要求提取显式数字示例。保存的真实规划回复离线重放时，保留本轮两项 FPS 要求，移除所补的父题示例；91 项比较定向检查通过。压缩及内容质量仍需真实复验。 [实测与规划回放](deep-research-evidence/d5-current-request-scope-replay-20261125.json)

D5-v17 在同组比较配置下单次复测本轮范围修复，仍沿用 v49 的真实报告及 43 条证据。9 次模型调用、42,597 Token、62 秒，外部搜索与全文下载为零。父题的数字示例未再被补入，但模型将仅在父题出现的 FPS 排名表述用作联合义务的引用。压缩响应以正常结束状态返回，服务端仍拒绝发布，未生成子报告。父运行、成果和材料范围已逐项核对，原服务已恢复。这一轮确认数字示例回归修复已生效，后续仍需限定新增义务的当前提问锚点并核对压缩结构。 [真实运行及范围核对](deep-research-evidence/d5-current-scope-first-real-20261125.json)

用 D5-v17 保存的三段比较响应和最终压缩响应，重走实际综合与发布前的长度检查。初稿可见长度为 948 字符，压缩后仍为 634 字符，高于用户的 200 字限制。没有改变已绑定的比较主体、指标或范围；其中边界段本身长 400 字符，固定排版另占 133 字符。下一版需同时约束新任务的本轮原文锚点，并让同一证据和范围可在短问答中使用精简的展示名称与布局。此次回放保持原失败结论，没有生成或发布新的科学内容。 [压缩检查回放](deep-research-evidence/d5-v17-compaction-replay-20261125.json)

新建追问启用初始规划版本 4。规划提示将本轮提问、补充要求与父任务背景分别传入；父任务可用于指代理解和材料复用，义务及比较角色必须逐字锚定本轮提问或补充要求。D5-v17 的真实回复在旧校验下误收父题引用，新校验在检索前拒绝该回复。同一结构用本轮引文构造的独立夹具可通过原规划检查。139 项定向检查通过。此次回放没有新增模型调用，也未验证短报告压缩或科学内容已通过。 [当前提问锚点回放](deep-research-evidence/d5-current-anchor-replay-20261125.json)

将 D5-v17 同一失败稿中两篇论文的简称绑定到实际引用，并用普通段落重新计算长度。只更换布局为 523 字，只缩短标题为 400 字，两者结合为 289 字。200 字要求仍须从初稿开始减少正文与证据边界之间的重复。此次为离线诊断，没有发布报告。 [短答布局测量](deep-research-evidence/d5-v17-short-layout-probe-20261125.json)

新版对明确限制在 300 字以内的比较追问采用带引用链接的短段落。用户要求表格时沿用表格。当追问只要求解释跨论文可比性时，规划将该解释作为一个联合目标，测量口径用作证据，初稿从共同字数预算出发。短段落仍使用原有证据权限、科学核验和发布字数检查。将 D5-v17 未改写的失败稿投影到新版生产渲染器，正文从 634 字降至 297 字，仍超出 200 字。真实生成需验证更短的结论和原文支撑。 [生产渲染回放](deep-research-evidence/d5-short-prose-production-replay-20261125.json)

使用 D5-v17 的实际证据重放单一联合目标时，发现继承证据的旧目标标签会导致本轮请求构造出错。修复后，只在模型请求中投影本轮目标引用，证据本身及版本归属保持完整。生产综合路径保留全部 57 条已读证据，使用预制规划和响应编译成一个 70 字的草稿，引用两篇论文。此次只验证请求构造、字数和引用路由，未发布报告。 [真实证据离线预检](deep-research-evidence/d5-short-joint-evidence-preflight-20261125.json) · [短答实现全量离线回归](deep-research-evidence/d5-short-comparison-prose-full-20261125.json)

核对 D5-v18 的原始响应，确认当时模型把两篇论文的测量设置写进单句 `setting` 字段，旧代码因字段形态拒绝草稿。新版短续问可把这种单句按原文编入评估设置，仍要求每句锚定所属论文，并交给原有事实及整答审核。将原响应通过设置编译及正式报告字数校验，保留 E3、E16 两条引文，正文为 106 字，低于用户指定的 200 字。此回放未调用模型、未发布报告，也未改判 D5 的科学验收。

用同一 D5 续问的保存取证从综合阶段单次复测。一次综合、两次核验，均由 Terra 完成，共 14,553 Token、32 秒，未重新检索。草稿通过编译，但审阅理由里的「两项」被计为未绑定数值，系统仅发布未达结论状态，未调用整答审核。人工核对两份 PDF 后发现，原始 3DGS 第 8 页同样报告使用 A6000（Mip-NeRF360 除外），该段未进入此次综合。首页的 1080p 说明渲染能力，不能据此确认两篇论文的 FPS 测量分辨率一致。父报告记录与材料范围经核对一致，现用工作区未写入。 [真实续问复测](deep-research-evidence/d5-short-openai-followup-real-20261127.json)

核对该隔离运行与现行新任务配置后，确认回放脚本漏载了测量协议优先规则。使用隔离数据库及生产服务入口从原父报告创建续问，确认继承 43 条证据。用该入口产生的完整配置复用此前取证结果，综合请求同时保留 LightGaussian v6 第 7 页与原始 3DGS v1 第 8 页的 A6000 原文，后者保留 Mip-NeRF360 例外。请求为 23,991 字节，低于 24,000 字节上限，无重复检索。新版范围核验要求描述缺少的条件，省略与科学判断无关的计数，仍拒绝未绑定的新增数值。215 项定向回归通过。此次无真实模型调用，既有运行和首次复测结论保持原样。

用生产入口生成的完整配置单次复测，继承 43 条父报告证据并从已有取证继续。Terra 共调用 5 次，消耗 25,504 Token、51 秒。隔离发布的正文为 156 字，引用两篇论文各自的 A6000 设置和 Mip-NeRF360 例外，通过逐项事实核验。整答审核仍为部分覆盖，报告列了未对齐的条件，未说明这些条件可独立影响 FPS、因而比值不能隔离方法本身的影响。生产工作区未写入，结果不计作 D5 科学内容通过。 [现行配置真实复测](deep-research-evidence/d5-default-profile-followup-real-20261127.json)

新版短续问为速度比值或排名的原因问题明确要求给出上述推理，并区分渲染能力与实测速率所用条件。在同一历史取证上离线构建请求，保留两篇论文的正文测量设置，输入为 24,000 字节，本次未调用模型。

单次真实续问复测产生了条件未对齐会独立影响 FPS 的解释，模型却将原因混写进结构化的「待比较条件」字段。首批事实核验还将 1080p 能力说明中的限定解读为排除 1080p 计时分辨率，因证据不足拒绝该观察项，未发出整答审核。Terra 共调用两次，14,129 Token、29 秒，无重新检索、自动重复调用或生产工作区写入。 [原因续问真实复测](deep-research-evidence/d5-speed-rationale-real-20261127.json)

对于只要求解释速度比值或排名的单个短续问，新版综合请求要求一段引用双方论文的推断正文，写清为何无法直接计算及有效比较应对齐的条件。结构化边界分支在该任务中按目标隔离。离线回放用同一历史取证达到首个模型请求，保留两篇正文测量设置，请求为 23,814 字节。此修复尚未运行真实模型。

按该配置单次真实复测，模型生成 134 字的引用段落，解释条件未对齐为何使比值无法隔离方法差异，并给出应统一的对照条件。审阅模型报告支持，但服务端把理由里的「统一条件」误计作「一条」，事实核验未放行。Terra 调用两次，14,391 Token、31 秒，无重新检索。修复仅在新的审核数字扫描中识别该固定词组；真实组数或约束条数仍需绑定。用同一原始核验回复离线回放，新版接受一条结论并组装出 17,676 字节的整答审核请求，尚未发送。144 项相关离线测试通过。 [解释段落复测与回放](deep-research-evidence/d5-speed-explanation-prose-real-20261127.json)

只发送上述整答审核请求一次。Terra 新增 5,625 Token、13 秒，继承生成与逐项核验的两笔真实调用后合计 3 次、20,016 Token。整答三项检查均通过，一致性通过，原 134 字正文及引文保持不变，并生成 `complete` 发布记录。核对 LightGaussian v6 第 7 页与原始 3DGS v1 第 8 页，确有同为 A6000 的设置和原始 3DGS 使用查看器计帧的说明，回答保留计时、场景和分辨率未对齐的条件边界。未重新生成、检索或写入现用工作区。固定开发案例的内容通过，未计入留出验收。 [整答审核实测](deep-research-evidence/d5-speed-explanation-final-audit-20261127.json)

将真实父报告和子报告原样通过隔离 Java/Python HTTP 链路交付。已验收父子独立成果、父报告保持原样、重复投递去重及 Java 重启后读取同一工作区。子报告的实际引用按证据 ID 跨片段合并后，保留 LightGaussian v6 第 7 页及原始 3DGS v1 第 8 页。交付复验使用材料就绪夹具，模型调用与生产写入均为零。 [交付复验](deep-research-evidence/d5-speed-explanation-final-audit-20261127.json)

## D3 四组实验的输入与状态归属

原始 3DGS 开发题第六次真实回复通过传输层结构校验，但将三个待准备输入的状态声明为已存在。去掉这三条无效声明后重放，仍发现四次克隆重复定义了同一批状态。新版方案格式要求由已提供输入声明初始状态，待准备输入的状态由准备步骤创建，每个状态拥有唯一创建者。原回执的材料范围和 20 条证据保持一致，新版请求为 28,983 字节，低于 32,000 字节上限。针对性检查 105 项通过，全量离线回归 9,897 项通过。 [真实失败回执](deep-research-evidence/d3-shared-null-leaves-real-20261125.json) · [状态归属回放](deep-research-evidence/d3-prepared-input-catalog-replay-20261125.json) · [全量离线回归](deep-research-evidence/factorial-prepared-input-catalog-full-20261125.json)

原始 3DGS 开发题第七次独立尝试使用新版候选服务，在首次任务要点解析时收到 DeepSeek HTTP 402。未进入方案生成和科学核验，账本保留本次预留，未收到已结算 Token。原服务及全部现有任务、运行和调用记录已核对恢复。本次终态与下节历史未确认运行的 ID 不同。 [候选装载](deep-research-evidence/d3-shared-asset-catalog-candidate-load-20261125.json) · [单次尝试与恢复](deep-research-evidence/d3-shared-asset-catalog-real-20261125.json)

用 D3-v8 的原始生成请求重放，确认其模型响应把克隆步骤标为共享作用域，并给每组单独声明九个状态 ID。新版在单个四组克隆步骤中，每种可变状态只声明一次，各组独立持有同名副本。因子只引用组内状态，资源计量按状态 ID 去重，公共步骤的预算和分组训练预算分别绑定。新版请求为 31,592 字节，限额为 32,000 字节，材料、证据、原有结构校验和调用预算均保持一致。原始 36 项响应仍被拒绝，本次回放未调用模型。 [克隆布局回放](deep-research-evidence/d3-v8-arm-clone-layout-replay-20261126.json)

## 比较、实验方案与独立留出题的分组回放

同一候选通过 10,008 项全量离线测试，随后单次执行 D2-v55、D3-v9、D5-v18、InfLLM 和 AWQ。D2 发布部分报告，D5 新增子报告并保留父报告，两例比较设置都因字段结构错误未通过。D3 已声明四组各自独立的克隆状态，但缺少克隆操作。InfLLM 获取指定版本全文并生成报告，遗漏未选块保留在 CPU；AWQ 的 23 条证据均无结构化表格，草稿混用 0.1% 与 1% 列，未生成报告。五例均未通过科学内容验收。原服务已经恢复，恢复前后任务、运行与账本快照一致。 [五例运行回执与恢复](deep-research-evidence/comparison-and-factorial-real-batch-20261126.json)

新版比较提示明示设置的主体、属性、值与本论文证据。用真实记录重建联合生成请求，D2-v55 为 23,970 字节，D5-v18 为 23,945 字节；两例均保留论文绑定和必要证据，仍在 24,000 字节限额内。另回放曾超限的 D2-v54，保留 10 条必要证据及 14 个前提包，需求为 23,904 字节。77 项定向测试通过。

新版实验方案由程序根据每个显式因子和级别分配组别，并要求每个非干预步骤提供具体操作。旧 D3 响应即使补充克隆操作，仍会因为缺失开启处理、预算重复和资源计量不完整被拒绝。用原 D3-v9 的 20 条证据重建请求，包含结构约束的体积从 29,531 增至 30,265 字节，仍在 32,000 字节限额内。139 项定向测试通过。两处修复均在本地完成回放，尚待合批真实验证。

AWQ v1 的 GROBID 输出把表 1 和表 2 的数据合在同一区域，v2 没有输出表 1。新版依据 PDF 横线、表注、父级表头、百分比列位置及完整文本行恢复表 1。用冻结的两版 PDF 和本机 GROBID 输出重放，两个版本均在第 3 页恢复 3 条结构化记录，题目所需的 12 个数值通过分块和按表号取证。回放 QuaRot v2 第 8 页的既有拆表案例仍可读回。AWQ 现用索引未改动，首次科学验收结论保持原记录。 [AWQ 表格解析回放](deep-research-evidence/awq-ruled-percentage-table-replay-20261126.json)

原 InfLLM 回复缺少存留位置。重放原始请求确认，旧生成证据仅保留「保留全部记忆单元」的段落，而未传入第 4 页说明 CPU 存留与 GPU 当步保留的原文。新版针对明确询问存放位置的目标，把该段与当步选块评分的原文一并交给生成环节，输入为 23,877 字节，符合原 24,000 字节上限。Quest 的原文选择和请求容量保持一致。两例均在模型发送前结束回放。 [外部阅读生成输入回放](deep-research-evidence/infllm-storage-location-replay-20261126.json)

新独立 H3 使用 RetrievalAttention v2，要求从空任务联网取得固定版本，并解释 CPU 侧索引检索、GPU 保留区和两侧注意力结果的合并。以编号、标题和评审 PDF 哈希检查本机 477 个运行、19,803 个索引字段、182 个任务及外部缓存，未发现使用记录。预检请求只包含问题、空材料、外部来源策略和标准预算。评审文件未导入应用，模型未调用。 [冻结定义](DEEP_RESEARCH_RETRIEVALATTENTION_EXTERNAL_HOLDOUT_20261126.json) · [预检证据](deep-research-evidence/retrievalattention-external-holdout-preflight-20261126.json)

候选 `455812b14` 通过 505 个模块、10,019 项全量离线回归，保留 10,008 个既有用例。真实批次中，D2 与 D5 都通过了此前失败的设置字段编译。D2 保存了跨论文 FPS 比较边界与原表同口径示例，整体仍为部分结果。D5 父报告、材料与调用账本核对一致，短追问仍未形成通过终审的联合结论。D3 给出了四个显式因子级别和所需克隆操作，仍因公共准备预算重复分配和显存计量对象不完整被拒绝。 [全量回归](deep-research-evidence/research-finalization-batch-verified-full-20261126.json)

RetrievalAttention 实际联网下载指定 v2 正文，16 页及哈希与评审件一致，缓存未命中。报告说明了 CPU 和 GPU 分别计算再合并，但遗漏完整的存留分工、GPU 固定窗口与重新加权细节。AWQ 的两篇专用测试材料已重解析，生成拿到两版结构化表格和正确的 1% 列；草稿仍把两个论文版本标签互换，压缩至 410 字时超过 400 字上限，未发布。五例均无科学验收通过，未自动重试。原服务已恢复，恢复前后任务、运行与账本快照一致。 [真实执行与恢复回执](deep-research-evidence/research-finalization-real-batch-20261126.json)

用 AWQ 保存的失败回执与两份现用索引回放。旧请求在每版只带入 OPT‑1.3B 的结构化行，部分绑定指向未附解析单元格的普通正文。新路径从同一表号、论文及索引版本中保留两行，四个结构化证据片段全部进入 23,936 字节的生成请求。对照草稿改用已核对的表格引用后，程序按 PDF 文件哈希对应的原页版本和单元格生成测量正文，显示长度为 384 字符。两个版本的原数值归属通过表格检查，保留原版本互换推断用于确认拒绝路径。81 项定向测试通过。此次未发布报告，也未重新调用模型。 [版本归属回放](deep-research-evidence/awq-version-ownership-replay-20261126.json)

D3-v10 的真实草稿把三个连续准备步骤写在同一壁钟预算下，同时希望用训练期间的分组峰值记录回答显存问题。新版显式支持连续准备预算与逐组训练峰值记录。对原草稿补充这两处绑定后，通过结构检查，保留旧草稿的训练配置、引文和终止条件。生成、审核、修订请求分别为 30,415、31,876 和 31,910 字节。审核请求以简短检查索引复用已列出的验收标准，审核与修订均保留必需原文及事实自引证据，保持 32,000 字节上限。原草稿仍有三条引文数值预检未通过，修订请求回放在发送前停止。194 项定向测试通过。 [D3 资源计量与容量回放](deep-research-evidence/d3-resource-accounting-replay-20261126.json)

### AWQ-v3 与 D3-v11 合批验证

候选 `95d5851ca` 通过 506 个模块、10,037 项离线测试，保留前一版的全部 10,019 项。首次切换时，候选通过健康检查，但长参数形式的源码哈希校验未完成，原服务自动恢复。复用同一个候选容器，通过标准输入传入校验脚本，核对容器源码、PDF 依赖、历史任务与调用记录。两例各提交一次，均无自动重试。结束后恢复原服务，复核任务、运行与调用账本一致。 [全量回归](deep-research-evidence/research-reference-and-resource-full-20261126.json) · [候选校验](deep-research-evidence/research-reference-and-resource-candidate-load-20261126.json)

- **AWQ-v3** 用时 64 秒、6 次模型调用。生成草稿正确绑定两个版本的 12 个表格单元格，但多个段落重复列数。紧凑编辑原样保留这些段落，展示正文 613 字符，高于 400 字符上限，最终无报告。该复测用于验证修复，首次独立科学验收保持原结果。
- **D3-v11** 用时 88 秒、7 次模型调用。四组实验草稿通过了方案结构检查。7K 与 30K 两个配置的事实与实际引用不匹配，未进入科学审核。修订响应使用了展示层的数组路径，离线重放复现 `Invalid array index`，最终保存未完成状态与材料。

开发中的失败先复用已保存的响应定位到一个阶段。AWQ 检查数值只展示一次时能否达到字数预算并保留各项回答。D3 检查修订输入能否提供正确的可编辑路径和对应原文。定向回归完成后再按候选合批跑全量测试与发布验收。 [本轮结果](deep-research-evidence/research-reference-and-resource-real-20261126.json)

回放 AWQ 的原始草稿时，应用把 12 个已绑定的数值合在同一段，只展示一次。离线编辑夹具保留对比判断和共同结论，合计 238 字符，通过引文与数值预检。回放 D3 的原始草稿时，应用在修订请求中给出事实正文与引文数组的可用路径。夹具将 F8 的引文指向同一输入中直接报告 7K 和 30K 的段落，修订请求为 30,338 字节，事实预检未再报错。237 项定向回归通过，两个夹具均未访问模型，尚待真实生成与正式审核。 [定向回放](deep-research-evidence/research-revision-targeted-replay-20261126.json)

候选 `04ed493ea` 在本机通过 506 个模块、10,039 项离线测试，保留前一版全部 10,037 项。两个沙箱内尝试分别遇到 Windows 路径长度限制和回环套接字初始化停滞，最终记录来自完整的本机执行。候选加载时逐项核对运行源码、PDF 依赖与历史任务及调用记录。 [全量回归](deep-research-evidence/revision-rows-paths-native-full-20261126.json) · [候选校验](deep-research-evidence/revision-rows-paths-native-candidate-load-20261126.json)

- **AWQ-v4** 用时 109 秒，8 次模型调用。草稿保留了 12 个表格绑定，但差异论断把六条测量值重复放入「已报告设置」，超过该结构的四条上限，还把已取证的数值差异列入「尚无法判断」。拒绝了该论断，后续未形成核验通过的完整结论。多行压缩没有在此次运行中得到端到端验证。
- **D3-v12** 用时 87 秒，7 次模型调用。四组方案通过结构校验，事实预检发现缩放系数及实验场景数量两条引文未能支持数值。修订请求在组装后为 33,331 字节，超过 32,000 字节上限，未发出；完整审核请求为 35,515 字节。下一轮先用已保存输入验证定向事实修订的请求容量，同时验证完整审核能覆盖所有要求及引文。

两例各提交一次，均未自动重试。原服务已恢复，恢复前后的任务、运行与调用账本一致。两例均未通过科学内容验收。 [实测与恢复证据](deep-research-evidence/revision-rows-paths-native-real-20261126.json)

用保存的 D3-v12 请求回放。两条问题只涉及来源事实，因此修订输入包含待改事实、准确路径及原文，服务端拒绝修改其他字段或清除原有待解决项。修订请求由 33,331 缩至 19,279 字节，模拟修订后事实预检无错误，重复读取修订回执未再次调用。完整审核仍保留 29 项检查，实际输入 35,471 字节，尚未发送。AWQ 的草稿要求显式区分已报道差异与缺乏证据的归因，并指定精确的单元格绑定字段。用实际草稿、模拟差异正文和规范化绑定字段回放，保留全部 12 个数值与原回答义务，344 字符通过预检。169 项定向测试通过，两例均未重新调用模型或获得新的科学验收结论。 [定向回放证据](deep-research-evidence/targeted-fact-repair-and-revision-findings-replay-20261126.json)

D3 完整审核优先使用单次请求。输入仍超限时，来源事实与科学设计检查分两次送审，两次均携带完整方案和相应的原文依据。用已保存的 D3-v12 草稿和修订夹具回放，第一组 28,468 字节，覆盖 12 项来源事实。第二组 31,794 字节，覆盖 17 项设计与用户要求。两组合计保留全部 29 项检查和原有四项待解决事项。模拟首批响应落盘后中断，仅继续第二批。交叉替换响应及引用另一批独有证据均被拒绝。177 项定向测试通过，尚未调用真实模型或通过科学验收。 [分批审核回放](deep-research-evidence/d3-partitioned-review-replay-20261126.json)

候选 `a69c69efa` 在本机通过 506 个模块、10,041 项离线测试，保留前一版全部 10,039 项。测试用时 17 分 22 秒，排队等待复测的首个脚本超时，未加载候选或提交研究。回归完成后加载候选并核对源码、依赖及历史数据，两例各提交一次。 [全量回归](deep-research-evidence/partitioned-review-native-full-20261126.json) · [候选校验](deep-research-evidence/partitioned-review-native-candidate-load-20261126.json)

- **D3-v13** 用时 90 秒、7 次模型调用。事实修订请求为 16,797 字节，真实发送一次。修订改写了措辞但保留两条原引用，A6000 与 7K/30K 的事实预检仍未通过。正确段落已在同一输入中，后续可根据记录的原文定位两个引用。科学审核未发送，分批审核仍需真实验证。
- **AWQ-v5** 用时 151 秒、10 次模型调用。发布部分报告，保留了对差异原因的证据边界。数值草稿含 12 个表格绑定，但列组索引与列键未准确对应原表，主文版本标签互换。此草稿含独立的证据边界，版本表渲染受整答分支条件限制。修订后压缩响应也未通过校验，两个版本的数值与共同结论均待验收。

两例均无科学内容验收通过，未自动重试。原服务恢复后，任务、运行和账本核对一致。 [实测与恢复证据](deep-research-evidence/partitioned-review-native-real-20261126.json)

AWQ-v5 原始草稿的 12 个数值在各自引用的原表行中均有唯一匹配。离线诊断使用引用的行号、列名与精确值还原列组位置后，应用按 PDF 版本生成了正确的 v1/v2 数值正文。这次诊断未修改现用索引或发布报告。

新版在同一已引用表格行内校对列组位置，只接受列名和精确数值唯一匹配的单元格。数值正文与证据边界可在同一份草稿中通过各自的校验，后续文字压缩保留已对齐的表格正文。回放 AWQ-v5 的原生成草稿，12 个单元格生成了版本正确的正文，证据边界保持一致，合计 264 字符。数值正文通过预检。D3-v13 的修订请求现提供同一来源版本中通过事实预检的候选引文。用候选引文模拟修订，两条事实均通过预检，修订请求 17,088 字节，后续完整审核请求 31,892 字节，保留该次方案的全部 23 项检查。178 项定向测试通过，两例尚待真实模型复测。 [绑定回放证据](deep-research-evidence/revision-cell-and-fact-binding-replay-20261126.json)

复核 RetrievalAttention 的已保存首次运行。全文读取产生 67 条证据，生成阶段的 20 条候选只传入六条，输入 23,996 字节，两个必要前提包仍不完整。第 4 页关于多数 KV 存放在 CPU、第 7 页关于初始和局部窗口 token、第 14 页关于两侧计算和合并公式的片段都存在于已读证据中，未全部进入生成请求。该题的下一步是检查外部全文生成的证据分配，优先保证每个明确子问题所需的原文可见。本次只读回执，未再次访问来源或模型。 [首次实测](deep-research-evidence/research-finalization-real-batch-20261126.json)

候选 `564e248b6` 通过 506 个模块、10,043 项本机离线测试，保留前一版全部 10,041 项。两项原有工作流测试分别耗时约 398 秒和 188 秒。等待回归的复测脚本先超时，未提交请求，验明回归通过后直接运行两例。 [全量回归](deep-research-evidence/fact-and-table-binding-native-full-20261126.json) · [候选校验](deep-research-evidence/fact-and-table-binding-native-candidate-load-20261126.json)

- **D3-v14** 用时 15 秒、3 次模型调用。规划和格式修正都把「不透明度处理」与「指标与显存计量」拼为摘录，原问题两者之间还有「执行顺序」。原文摘录校验拒绝该规划，方案生成、引文修订与科学审核均未触发。
- **AWQ-v6** 用时 137 秒、9 次模型调用。31 条已读证据来自两个版本，生成候选各九条。生成请求的固定字段为 19,987 字节，最终只向模型传入 v1 的四条证据。模型未能核对 v2，版本比较未通过核验。需要在分配生成输入时保证两个版本的表格证据同时可见。

两例各提交一次，没有自动重跑。原服务恢复后，任务、运行和调用账本保持一致。两例仍未通过科学内容验收。 [两例实测与恢复](deep-research-evidence/fact-and-table-binding-native-real-20261126.json)

只在原问题里有唯一连续位置时，将模型拼接的列表摘录扩展回原文。用 D3-v14 的两份保存响应回放完整规划节点，两次均保留原有计划项和字段，通过校验，未发起新的格式修正。AWQ 的版本对照优先把两版表格行放进同一证据包，用简明的表格核对说明留出原文空间。回放 AWQ-v6 的原证据，送入生成环节的两个版本均含表 1 第 2、3 行。固定说明由 19,987 字节降至 17,309 字节，完整请求为 23,986 字节，限额为 24,000 字节。仍有七个证据包未装入，答案完整性待实测。103 项定向测试通过，两例未重新调用模型。 [规划与证据分配回放](deep-research-evidence/literal-excerpts-and-revision-allocation-replay-20261126.json)

在独立回放原型中验证 RetrievalAttention 的生成输入。保留原问题、冻结目标、证据身份及论断输出字段，缩短通用说明，并把服务于存放位置、CPU/GPU 分工和合并规则的原文提前纳入。与首次运行同一份证据的输入相比，供应证据由六条增至 15 条，未完整装入的必要证据包由两组降至零。第 4 页两段和第 14 页一段关键原文均进入请求，输入为 23,949 字节。此结果只验证输入原型的容量和覆盖，现用代码及报告未改动，也未访问来源或模型。

同一原型在 InfLLM、Quest、PagedAttention、SnapKV 四份既有回执上完成对照回放。四例均保留原来传入的证据，且必要证据包没有增加缺口。RetrievalAttention 的优先顺序调整替换了部分原提示中的证据，后续需核对实际生成保留了原有正确内容并补全遗漏。五例均在 24,000 字节以内，回放停止在模型调用前。 [五例输入对照](deep-research-evidence/external-explanation-five-case-sweep-20261126.json)

隔离工作树将该方案接入外部全文解释的正常生成节点。五份回执全部保留原报告已接受的引文。RetrievalAttention 的输入为 23,663 字节，保留 14 条证据，两个必要证据包均装入；另外四例均装入 20 条证据，原有证据未被移除。103 项定向测试通过。隔离提交为 `f0373f275`，尚未并入本轮现用候选，也未进行新版真实生成。

同时复核 D2-v56 的两条比较修订。存储比较混入未绑定的训练耗时和存储值，渲染速度一栏又复述了限定在单一对照片段内的 FPS 数值。以原引文保留各向异性表示的紧凑性和基于瓦片的 GPU 渲染机制后，模拟草稿通过表格数值范围和事实预检。原配对示例、来源和其他表格行保持原样。此次未发送模型，仍需验证正常的比较修订流程能生成并核验这两条定性表述。

候选 `568d2af15` 通过 506 个模块、10,045 项全量离线测试，保留前一版全部 10,043 项。D3 与 AWQ 各提交一次，结束后恢复原服务，任务、运行记录和调用账本逐项复核一致。 [全量回归](deep-research-evidence/excerpts-revision-allocation-native-full-20261126.json) · [候选校验](deep-research-evidence/excerpts-revision-allocation-native-candidate-load-20261126.json) · [实测与恢复](deep-research-evidence/excerpts-revision-allocation-native-real-20261126.json)

- **D3-v15** 用时 108 秒、6 次模型调用。规划通过，方案生成请求为 30,332 字节，成功返回草稿。克隆步骤读取、配对声明引用了没有创建的 `shared_scene_meta`，导致五项结构错误。离线在共同的准备步骤中显式创建场景和图像状态后，保存的草稿通过结构编译，尚待科学审核。
- **AWQ-v7** 用时 336 秒、10 次模型调用。生成输入同时保留两版证据，应用保存完整报告。逐项核对确认两版两个模型的 12 个数值正确，版本标签一致，计数 276 字符。共同结论扩展为 0.1%–1%，也未明确指出用户指定的 1% 结果仍高于完整 FP16。本次通过了数值与版本绑定的开发验证，科学内容整体尚未通过，也不计入独立留出验收。

用 AWQ-v7 原始报告回放新版核验入口。旧规则把三条草稿全部交给语义核验。新版依照题目指定的 1% 设置，拒绝把两版共同结论扩展到表注的 0.1%–1%。两版第 3 页表 1 的 12 个数值、原引文及差异原因未知的说明均保留。程序根据原表单元格说明两版各模型的 WikiText 困惑度排序均为完整 FP16、按激活保留 1% FP16、RTN，由低到高。离线报告候选计 275 字符。74 项定向回归通过。回放用模拟语义回调观测进入核验的论断，无新增模型调用、工作区写入或独立验收通过。 [指定设置范围回放](deep-research-evidence/awq-requested-common-setting-offline-replay-20261128.json)

候选恢复后并入外部补查的隔离提交。新输入在同一来源版本内优先装入与查询直接相关的存放、分工和合并原文。103 项定向测试和五份真实回执的输入回放已通过，新集成版本仍待全量回归与真实外部补查。 [集成前回放](deep-research-evidence/external-explanation-synthesis-replay-20261126.json)

## D3-v7 未确认结果的只读复验

2026-11-20，从实际工作区打开 D3-v7，运行版本 112 仍为 `paused/unresolved_unknown`。浏览器显示「请求结果待确认」，提供「查询状态」，不显示继续研究、补查或重试。点查询按钮和刷新页面只读取原运行，三次状态 GET 均使用同一运行 ID。工作区、研究接口响应和原始回执 SHA-256 均与复验前一致，零写入、零模型调用。服务端允许停止，未在此复验中执行。

接口的 55,836 Token 是预算账本计数，含 17,656 已结算额度和 38,180 未确认调用预留。预留不能用于推断实际调用用量或费用，接口费用保持未知。历史 `plan_experiment_shared` 在 90 秒超时前未保存完整响应。真实实验方案的科学完整性仍须验证。既往模拟回放只证明审核输入容量可容纳指定测试方案。 [历史运行回执](deep-research-evidence/shared-experiment-d3-v7-20261117.json) · [审核容量回放](deep-research-evidence/shared-experiment-actual-graph-review-capacity-20261117.json)
