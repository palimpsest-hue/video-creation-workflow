# 融合视频创作工作流 · 实操参考

来源映射、模板、参数表和命令配方。SKILL.md 是主干，这里是按需查的细节。

## 一、15 个项目的精髓与取舍

| # | 项目 | 提取的精髓（保留） | 舍弃 / 降级 |
|---|---|---|---|
| 1 | masonmosen/muse-video-prompt-skill | 六段式提示词、多段 snapshot 接续拼接、抽帧验证、案例卡沉淀、诚实线（锁脸弱先说） | 依赖 Muse 内置视频，该通道 2026-12-01 仍被地区封锁，生成步必须留备用通道 |
| 2 | LuoJiangYong/muse-video-skill | 六角色虚拟剧组、8+1 阶段管线、Director 门禁 ≤2 轮、案例命名代替形容词、资产 ID 引用链、Phase 7.5 把策划编译成下游调用、字幕层与音频层与画面解耦 | 它只做前期不渲染。38 案例库不整库搬入，按需命名引用即可 |
| 3 | aicodedecode/awesome-muse-skills | 技能发现方法：目录只当字典查，thin center + 按需加载 | 不整仓安装（2,648 个技能），Muse 无官方安装流 |
| 4 | resemble-ai/chatterbox | 声音克隆 + 情感朗读，适合固定旁白音色 | 本机无 GPU 跑不动，且只克隆本人/已授权声音。降为 GPU 机上的可选层 |
| 5 | Stability-AI/stable-audio-tools | 文本生成 BGM/音效，音乐与人声分轨 brief | 同上，GPU 可选层。本机先用现成音频能力顶替 |
| 6 | m-bain/WhisperX | 逐词时间戳对齐 + 说话人分离，字幕精度的来源 | 全量模型本机慢。轻量场景用普通转录 + 手工校时 |
| 7 | modelscope/FunClip | 靠转录文本选高光片段，而不是肉眼拖进度条 | 不装整仓，只保留方法用于 Route C |
| 8 | Breakthrough/PySceneDetect | 确定性场景切分，先切镜再判断内容 | 本机可用 FFmpeg scene 检测替代，逻辑一致 |
| 9 | Huanshere/VideoLingo | 字幕管线顺序：转录→按语义切分→翻译→重对时→配音 | 与 6/7 功能重叠，只取管线顺序，不装整仓 |
| 10 | sonlovinbot-team/Muse-animated-short-film | 3 问 intake、character sheet 锁角、story bible、K1..K(N+1) 关键帧 match-cut、首帧→尾帧生成、画幅锁、逐阶段确认点 | 原文为越南语且绑定其工具链，只取管线骨架 |
| 11 | remotion-dev/skills | 代码即视频：React 写片、逐帧确定性渲染、可复用模板 | 与用户既有精简栈（Three.js+GSAP+Remotion+FFmpeg）合并为 Route B |
| 12 | LottieFiles/motion-design-skill | 运动三支柱（Why/What/How）、运动人格、时长/缓动表、迪士尼 12 原则的 UI 化改编 | 原版面向 UI 微交互，只取时长表与原则，不取其组件模式 |
| 13 | Aenvo/MuseLink | 远程连接用户自己的电脑执行重活 | 它不是后期工具。定位改为 GPU 机调度层 |
| 14 | k4yt3x/video2x | 超分 + 帧插值作为最后一步的画质上限 | 永不作为烂素材的补救，本机不跑 |
| 15 | FFmpeg | 归一化、拼接、混音、烧字幕、导出的确定性骨架 | 无 |

融合原则（沿用用户既有方法论）：骨架只留一套（前期策划包 + 分段生成/渲染 + 抽帧验证 + 分层音频字幕 + FFmpeg 总装），其余项目只 graft 机制，不整仓搬运；单一事实源是项目文件夹，策划包锁定后下游只读。

## 二、项目文件夹（单一事实源）

```
~/workspace/video-projects/<slug>/
├── 00_brief.md          # 3 问答案、路线、限制声明、平台目标
├── 01_package/          # 剧本 / 分镜表 / 美术方向 / 角色锁 / 每镜编译提示词
├── 02_assets/           # 按资产 ID 命名的参考图、角色表、关键帧 K1..Kn
├── 03_segments/         # 每段视频 + 同名 _qc.md 抽帧结论
├── 04_audio/            # VO 脚本（带时间标）、VO、BGM、SFX（分轨）
├── 05_subtitles/        # 字幕源文件（srt/ass），与画面分开维护
├── 06_edit/             # 拼接清单、归一化中间件
├── 07_export/           # 平台版 + 存档母版
└── case_card.md         # 成败案例卡：有效提示词 / 漂移 / 修复 / 生成次数
```

## 三、六段式提示词模板（Route A 每镜一份）

```
1. 时长与画幅：<秒数>s，<16:9 / 9:16>，<帧率意图>
2. 主体：<资产 ID + 锁定描述，不重新形容>
3. 场景：<地点、时间、光线来源>
4. 节拍时间轴：0-3s <动作>；3-7s <动作>；7-10s <收束动作>
5. 镜头语言：<景别、机位、运镜、速度>
6. 声音与对白：<环境声、音乐情绪、对白原文及语气>
限制清单：<不出现什么：文字、水印、多余人物、变形部位……>
变体：POV 生活流（第一人称、手持微晃）/ 口播（正面中景、口型优先）/ 多段长片（本段尾帧 = 下段首帧，写明接续点）
```

## 四、运动参数速查（Route B，源自 motion-design-skill 并改编到视频）

运动人格四选一，全片统一：
- Playful 活泼：150-300ms 等效节拍，overshoot 10-20%，适合娱乐/生活
- Premium 高级：350-600ms，缓动 (0.4, 0, 0.2, 1)，零 overshoot，适合品牌/产品
- Corporate 稳重：200-400ms，缓动 (0.2, 0, 0, 1)，overshoot 0-3%，适合讲解/数据
- Energetic 燃：100-250ms，expo-out，overshoot 15-30%，适合预告/高光

视频化换算：UI 的 ms 表换成帧与节拍用——入场元素 stagger 2-4 帧一组、全组不超过 15 帧；标题先行、数据跟随、装饰最后；出场比入场快约 30% 且用 ease-in；循环动效（呼吸、漂浮）周期 2-4s、幅度宁小勿大。

必查原则：预备动作（anticipation）、缓入缓出、跟随与重叠、弧线运动、次要动作衬托主动作。线性匀速只允许机械主体。

## 五、FFmpeg 命令配方（本机已验证 ffmpeg 8.1.2）

归一化单段（拼接前每段必做，参数按项目 brief 改）：

```bash
ffmpeg -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30" -c:v libx264 -pix_fmt yuv420p -c:a aac -ar 48000 -y seg_norm.mp4
```

无损拼接（归一化后）：

```bash
printf "file '%s'\n" seg1.mp4 seg2.mp4 seg3.mp4 > 06_edit/list.txt
ffmpeg -f concat -safe 0 -i 06_edit/list.txt -c copy -y 06_edit/joined.mp4
```

人声压音乐（ducking 简版，sidechain 前先用固定配比）：

```bash
ffmpeg -i joined.mp4 -i bgm.wav -filter_complex "[1:a]volume=0.18[bg];[0:a][bg]amix=inputs=2:duration=first,loudnorm=I=-14:TP=-1:LRA=11[a]" -map 0:v -map "[a]" -c:v copy -y 07_export/final.mp4
```

烧字幕出平台版（母版保持无字幕）：

```bash
ffmpeg -i final.mp4 -vf "subtitles=05_subtitles/final.srt:force_style='FontSize=20,Outline=2'" -c:v libx264 -crf 18 -c:a copy -y 07_export/final_sub.mp4
```

场景切分（Route C 本机替代 PySceneDetect）：

```bash
ffmpeg -i long.mp4 -filter:v "select='gt(scene,0.4)',showinfo" -f null - 2>&1 | grep showinfo
```

抽帧质检：用技能自带脚本 `scripts/extract_frames.py <video> <out_dir> [count]`，已在本机对真实 MP4 实测通过。

导出规格默认值：竖屏平台 1080x1920 / 30fps / CRF 18-20 / 音频 AAC 48kHz / 响度 -14 LUFS；横屏 1920x1080，其余同。用户指定平台参数时以指定为准。

## 六、三道门禁与终检清单

- G1 策划包门禁：剧本、分镜、美术、角色锁、每镜提示词五件齐，且用户确认，才进生成
- G2 定样门禁：先出 1 镜样片或 1 张关键帧定风格，确认后才批量生成其余段
- G3 分段门禁：每段抽帧结论写入 `03_segments/<段名>_qc.md`，无结论不拼接

终检（对导出文件本身执行）：时长与 brief 一致 / 画幅正确 / 无黑帧与长静音 / 字幕与语音对位误差 <0.5s / 响度达标 / 首帧能独立成立（封面候选）/ 尾帧收束不截断 / 文件名与版本清晰。

## 七、两条现成路线（用户已定的起点，直接套用）

- 短视频（最快见效）：策划包（Route A 精简版）→ 六段式提示词 → 生成分段 → 抽帧验证 → 内置语音旁白 → FFmpeg 拼接导出。对应原清单的 1+4+9+15，但 4/9 只取机制、本机顶替实现
- 动画短片：character sheet 锁角 → story bible → 关键帧链 → 分段生成（或 Route B 代码渲染）→ VO → FFmpeg 总装 → 可选超分。对应原清单的 10+11+12+14，其中 14 仅在 GPU 机执行
