# PaperFlow

**用 Codex 读论文，给每条外文标注配上中文译文，再把研究判断追溯到原文。**

PaperFlow is a Codex skill for bilingual paper reading, Zotero annotations, and research coaching. It pairs selected passages with Chinese translations and helps readers test a research idea against prior work.

[快速开始](#quickstart) · [使用示例](#prompts) · [标注示例](#example) · [连接 Zotero](#zotero) · [更新与排错](#maintenance)

读完一篇论文后，你能否只看高亮就说清作者的主张？如果要复现实验，能否从笔记回到具体的判定规则？PaperFlow 围绕这两个问题组织阅读。**高亮保留论证主干，下划线标记值得回查的细节，子笔记把证据、译文和你自己的问题放在一起。**

有 PDF 就可以开始。要把结果写回 Zotero，需要另外配置支持相应操作的 MCP 服务。仓库包含 Codex 的阅读指令、标注规范和笔记模板，无需单独启动 PaperFlow 进程。

<a id="quickstart"></a>
## 快速开始

### 1. 安装到 Codex

以下命令适用于已安装 Git 和 Codex 的 macOS 或 Linux。两种方式任选其一。

**首次安装**　直接克隆到当前用户的技能目录，在不同项目中都可以使用。

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Misat0N/PaperFlow.git "$HOME/.agents/skills/paperflow"
```

**已有本地仓库**　如果源码位于 `~/ResearchTools/PaperFlow`，可以用软链接保留一份工作副本。若目标已经存在，先检查链接，避免重复创建。

```bash
src="$HOME/ResearchTools/PaperFlow"
dst="$HOME/.agents/skills/paperflow"
mkdir -p "$HOME/.agents/skills"
if [ -e "$dst" ] || [ -L "$dst" ]; then
  ls -ld "$dst"
elif [ -f "$src/SKILL.md" ]; then
  ln -s "$src" "$dst"
else
  echo "请检查源码目录中是否有 SKILL.md"
fi
```

<details>
<summary>从 researchSkills 工具集安装</summary>

在已克隆的 [researchSkills](https://github.com/ashleyxly/researchSkills) 根目录执行以下命令，取出该仓库指定的 PaperFlow 版本。

```bash
git submodule update --init -- PaperFlow
ls PaperFlow/SKILL.md
```

然后使用上面的软链接方式，把第一行换为 `src="$PWD/PaperFlow"`。如果已经通过独立仓库安装，无需重复链接。

</details>

### 2. 用一篇 PDF 验证安装

在 Codex 新会话里输入 `$paperflow`，选中技能并附上一篇可读取的 PDF。第一次建议先做一次小范围试读。

```text
$paperflow 请只读附件的引言和方法部分，找出作者要解决的问题和最关键的判定规则。
各选一处能独立读懂的原文，给出章节、PDF 页码、逐句中文翻译和一句解读。
如果证据不够，告诉我还需要读哪里。只在对话里展示，不写入 Zotero。
```

检查两点：回到标出的页面能否找到原句？遮住解读后，原文和译文能否说清判断成立的条件？若只有摘要，先把输出当作待核实的阅读问题。

<a id="prompts"></a>
## 选择阅读方式

| 你想解决的问题 | 可以怎么问 | 会得到什么 |
|---|---|---|
| 哪些工作最值得读？ | 找论文、更新文献清单 | 去重后的候选、匹配理由、证据范围和阅读优先级 |
| 时间有限，先读哪里？ | 推荐怎么读 | 阅读顺序、关键章节、读完应能作出的判断 |
| 我想自己推理 | 陪我读 | 原文位置、必要译文和一个问题，等待回答后继续 |
| 我需要一份可回看的笔记 | 做笔记 | 按主题组织的双语摘录、定位、解读和复习问题 |
| 我的想法已有工作做过吗？ | 研究精读、审查创新点 | 最接近的工作、覆盖范围、竞争解释、最小实验和撤回条件 |

### 找论文与安排阅读顺序

```text
$paperflow 我想了解工具型 Agent 怎样判断某次文件读取是否必要。
请检索公开论文，按 DOI、arXiv 编号和标题去重，标明哪些只看到了摘要。
优先找最可能已经解决这个问题的工作。我今天有 45 分钟，请给出阅读顺序，
每篇只留一个要回答的问题和一处最值得读的图表或段落。不要自动入库。
```

默认优先级为 **S 必读、A 精读、B 定点查阅、C 暂缓**。可以按时间缩小范围。15 分钟先看定义、关键图表和适用边界，45 分钟追查方法与对照，90 分钟再看附录与复现细节。外部检索取决于当前会话可用的搜索工具。

### 交互陪读

```text
$paperflow 陪我读这篇论文的实验部分。先让我判断作者的指标能否区分
“读取了无关文件”和“把无关内容发送给第三方”。给我证据位置和必要译文，
每轮只问一个问题，等我回答后再追问。先不要公布你的判断。
```

需要帮助时可以说“给一点提示”“跳过这一步”或“直接讲解”。想一次拿到完整笔记时，可以明确说“一次生成，保留独立作答区”。

### 审查研究想法

```text
$paperflow 请审查这个假设：只给工具返回必要字段，就能减少无关信息暴露，
且不降低任务完成率。找出最接近的工作，逐项列出已覆盖、部分覆盖和待核实之处。
再给出一个竞争解释，设计只改变一个变量的实验，说明什么结果会让我放弃这个假设。
请把作者观察、作者解释、你的推断和我的观点分开。
```

<a id="example"></a>
## 一条笔记如何对应原文

下面是为说明格式编写的**虚构示例**。所有数字仅用于演示。

**阅读问题**　限制返回字段的效果，能否推广到多工具任务？

#### 🟢 高亮 · 实验结果

> We evaluated both policies on 100 single-tool tasks. Field filtering reduced the number of tasks exposing unrelated fields from 28 to 9. We did not evaluate workflows involving multiple tools.

**译文**　我们在 100 个单工具任务上评估了两种策略。字段过滤将暴露无关字段的任务数从 28 个降至 9 个。我们没有评估涉及多个工具的工作流。

**解读**　统计单位是任务。最后一句限制了结论的适用范围，所以和结果一起高亮。仅凭这组数字，无法判断任务完成率是否发生变化。

#### 🔵 下划线 · 判定细节

> We counted a task only once even when the same field appeared in several responses.

**译文**　即使同一个字段出现在多次响应中，我们也只将该任务计入一次。

**解读**　复现时要按任务去重。直接累加每次响应中的暴露次数会得到另一个指标。

**子笔记中的后续问题**　如果单次响应只包含必要字段，连续几次响应合并后能否推断出任务无关的信息？这是读者可以继续检验的假设，尚无上述实验的支持。

### 标注规则

颜色表示内容类别，样式表示阅读层次。两种样式都保留原文、译文和可核实的位置。

| 颜色 | 主要用途 | 高亮示例 | 下划线示例 |
|---|---|---|---|
| 🟡 黄色 | 研究问题 | 现有方法的缺口 | 说明缺口的具体案例 |
| 🟣 紫色 | 定义与前提 | 威胁模型、指标定义 | 符号含义、补充约定 |
| 🔵 蓝色 | 方法 | 核心流程和判定机制 | 去重方法、参数选择 |
| 🟢 绿色 | 证据 | 主要对照结果 | 额外对照、消融结果 |
| 🔴 红色 | 作者明示的边界 | 失效条件或关键局限 | 补充反例、特殊情形 |

- **高亮**通常选择连续 2–4 个完整句子，必要时扩至整段。单句能独立说明问题时也可以单独保留。会改变结论的条件、否定或例外必须随主张保留。
- **下划线**通常选择一个完整的支撑句。若这个细节恰好回答了当前研究问题，就把它作为高亮。同一处原文只标一次。
- **分散的证据**分别摘录、翻译和定位，再放到同一个笔记要点下。不同段落的文字不能拼成一段引文。
- **解读深度**按需要选择。L1 提供对照翻译，L2 补充机制或比较口径，L3 在子笔记里增加可检验的问题或实验。没有每页标注配额。

<a id="zotero"></a>
## 连接 Zotero

PaperFlow 通过 Codex 当前可用的 MCP 工具访问 Zotero。不同服务暴露的能力不同。安装技能本身不会授予文献库权限。

1. 选择支持所需操作的 Zotero MCP 服务，按该服务的说明配置目标库和授权。先用只读权限试读。不要把密钥写入公开仓库或提示词。
2. 按 [Codex MCP 配置说明](https://developers.openai.com/codex/mcp/) 接入服务。使用 CLI 时可运行 `codex mcp list` 查看已配置的服务。
3. 在目标会话中做能力检查，再决定是否写入。把下面的占位符换成实际论文标题或 DOI。

```text
$paperflow 请只读检查 Zotero 中的《论文标题》。列出匹配的父条目、PDF 附件和版本。
逐项说明你能否读取全文与已有标注、定位选区、创建高亮、创建下划线、
写子笔记、回读标注与笔记。区分已验证、仅发现接口和不可用。不要执行写入。
```

| 当前能访问的内容 | 可以完成的工作 |
|---|---|
| 只有标题或摘要 | 筛选候选、提出待核实的问题 |
| 可读 PDF，无法写入 Zotero | 在对话中生成带定位的双语草稿 |
| 能写子笔记，无法创建 PDF 标注 | 经要求写入笔记，明确列出尚未写入 PDF 的选区 |
| 可创建高亮，无法创建下划线 | 在笔记中标记“拟划线，未写入 PDF”，保留两者的区别 |
| 可定位、写入并回读 | 逐条核对附件、选区、标注 ID、译文和子笔记 |

### 把笔记写回指定论文

确认目标后，可用下面的指令试写一个章节。

```text
$paperflow 请在刚确认的 Zotero 条目下处理方法章节。为核心机制创建高亮，
为值得回查的实现细节加下划线。每条外文标注都配中文译文。
生成一份带原文定位和标注回链的子笔记。复用已有标注，保留我手写的评论和颜色。
完成后回读，报告新增、复用、已译、应译和待核对的数量。
```

高亮和下划线的评论均以完整译文开头。有解读时，在译文和解读之间恰好空一行（连续两个真实换行）。写入前和回读后逐条核对分段。已有标注默认在子笔记中配译，只有明确要求时才原位补译。写入中断后先回读，再补缺项。无法核实页码、选区或回链时保留待核对状态。**草稿、已提交但未核验、已核验**是三种不同的交付状态。

<a id="maintenance"></a>
## 更新与排错

独立安装或链接到独立仓库时，下面的命令会检查工作区并尝试快进更新。若存在本地修改或分支分叉，请先检查差异。

```bash
git -C "$HOME/.agents/skills/paperflow" status --short --branch
git -C "$HOME/.agents/skills/paperflow" pull --ff-only
```

通过 researchSkills 安装时，在父仓库根目录执行 `git pull --ff-only`，随后执行 `git submodule update --init -- PaperFlow`。子模块跟随父仓库记录的提交，可能与独立仓库的最新版本不同。

| 遇到的问题 | 先检查什么 |
|---|---|
| Codex 找不到 `$paperflow` | 执行 `ls -l "$HOME/.agents/skills/paperflow/SKILL.md"`。确认文件可读，目录没有多套一层，再重启 Codex。 |
| 下载了新版，输出仍像旧版 | 用 `ls -ld "$HOME/.agents/skills/paperflow"` 检查实际链接目标。下载压缩包不会自动更新工作副本。 |
| 能搜到论文却读不到正文 | 检查目标条目是否有 PDF 附件，以及服务是否能读取该附件。也可直接提供 PDF。 |
| 只需要补译已有高亮 | 指定“只在子笔记里逐条补译已有标注，不新建 PDF 标注”，并要求列出缺译项。 |
| 标注仍然太短 | 指定“读前后段，把指代对象、对照组和限制条件一起选入，遮住解读后再检查一次”。 |

## 自定义阅读规则

| 文件 | 适合修改的内容 |
|---|---|
| [SKILL.md](SKILL.md) | 触发方式、选文、阅读流程与写入检查 |
| [references/annotations.md](references/annotations.md) | 选段长度、五色分工、两种标注样式与验收标准 |
| [references/standard.md](references/standard.md) | 标准双语笔记的章节、图表、公式和复习问题 |
| [references/research.md](references/research.md) | 交互陪读、近邻论文比较、竞争解释与实验设计 |
| [agents/openai.yaml](agents/openai.yaml) | Codex 中的显示名称、简介和默认提示词 |

更多安装位置与技能发现规则见 [Codex Skills 文档](https://developers.openai.com/codex/skills/)。
