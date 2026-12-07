# FabLab 导览机器人外观设计

面向 University of Nottingham Ningbo China（UNNC，宁波诺丁汉大学）FabLab 场景的机器人外观探索。设计融入部分“诺丁鸭”元素，以圆润的鸭形特征、胸前信息界面和科技感细节，探索具有校园辨识度的导览与交流形象。

本仓库记录设计者提供的手绘草稿、两款候选方案、四款废案、方案投票结果、骨架参考，以及使用 Blender 制作的头部与身子外观模型。概念图展示的完整机器人与当前实际完成的建模范围分别记录；当前模型尚未完成机械结构适配。

![当前头部与身子模型](assets/renders/Robot_Preview.png)

## 设计过程

1. **手绘探索**：观察正面、侧面与局部关系，探索鸭嘴、面罩、胸前屏幕和翼状手臂的组合。
2. **方案发散**：保留两款候选方案及四款废案，记录不同造型与结构表达。
3. **方案投票**：提供的投票截图共记录 22 票。“小黄鸭2”获 11 票（50%），为票数最高方案，其圆润、短翼外观对应本次建模参考；“小黄鸭1”获 8 票（36.36%）。
4. **外观建模**：根据圆润方案的单张效果图重建头部、身子与外观细节，约束肩部宽度为 550 mm、底部最大宽度为 700 mm。侧面深度与背部形体由建模补全。
5. **迭代与导出**：修整肩部过渡、胸前面板贴合、底座轮廓与灯带关系，导出可供 Fusion 插入的 OBJ、STL 网格。

详细说明见 [设计说明](docs/design-rationale.md) 和 [建模过程与验证](docs/modeling-process.md)。上述步骤是对现有资料与实际建模工作的整理，不是连续录屏或逐次保存的历史版本。

## 草稿、方案与废案

| 资料 | 内容 |
| --- | --- |
| [初始手绘草稿](assets/sketches/initial-sketch.png) | 正面、侧面和头部局部形态探索 |
| [方案 1](assets/concepts/proposal-01.png) | 圆润短翼、裙摆式身壳；本次头身建模采用的参考图 |
| [方案 2](assets/concepts/proposal-02.png) | 鸭形面部、机械臂、轮式底盘与手臂外壳分件表达 |
| [废案 1](assets/alternatives/alternative-01.png) | 修长拟人比例、环形眼睛与鸭形脚部 |
| [废案 2](assets/alternatives/alternative-02.png) | 紧凑体态、钟楼式头部装饰与透明背包 |
| [废案 3](assets/alternatives/alternative-03.png) | 骑士盔甲、羽冠与徽章式细节 |
| [废案 4](assets/alternatives/alternative-04.png) | 完整鹅身、翼状机械臂与可升降轮式底座 |
| [骨架参考](assets/references/skeleton-reference.jpg) | 中央立柱、双臂与移动底座的结构布局参考 |
| [投票结果](assets/evaluation/proposal-voting.png) | 原始投票截图，保留票数与百分比 |

![初始草稿](assets/sketches/initial-sketch.png)

### 两款候选方案

| 方案 1：圆润短翼外观 | 方案 2：机械臂外观 |
| --- | --- |
| ![方案1](assets/concepts/proposal-01.png) | ![方案2](assets/concepts/proposal-02.png) |

### 方案投票

| 截图中的方案名称 | 票数 | 截图百分比 |
| --- | ---: | ---: |
| 小黄鸭2 | 11 | 50% |
| 小黄鸭1 | 8 | 36.36% |
| 矮鸭鸭 | 1 | 4.55% |
| 武士鸭 | 1 | 4.55% |
| 弹簧鸭 | 1 | 4.55% |
| 拟态鸭 | 0 | 0% |

百分比按截图记录，显示值经四舍五入；截图未提供投票人群、投票方式或方案获选原因。票数最高表示本次方案偏好，不能据此推断可制造性、使用安全性或导览效果。

## 模型与下载

| 文件 | 用途 |
| --- | --- |
| [Blender 原文件](models/UNNC_Robot_HeadBody.blend) | 保留独立对象、材质、灯光和相机，可继续调整外观 |
| [OBJ 网格](exports/fusion/Robot_HeadBody_mm.obj) + [MTL 材质文件](exports/fusion/Robot_HeadBody_mm.mtl) | Fusion 网格参考；下载后放在同一文件夹，材质呈现取决于导入软件 |
| [STL 网格](exports/fusion/Robot_HeadBody_mm.stl) | 几何外形参考，导入时选择毫米 |
| [正面预览](assets/renders/Robot_Front.png) | 比例观察 |
| [三分之四角度预览](assets/renders/Robot_Preview.png) | 外观与材质观察 |
| [尺寸记录](models/dimensions.json) | Blender 建模尺寸检查 |
| [导出检查](exports/fusion/export_check.json) | STL 实际顶点边界与三角形数量 |

在 GitHub 文件页面使用 **Download raw file / 下载原始文件**，或从仓库 **Code → Download ZIP** 获取全部文件。

### 尺寸与当前边界

- 肩部指定截面宽 **550 mm**；它指躯干上部指定截面，不包含未建模的手臂，也不是身壳整体最大宽度。
- 底座最大宽 **700 mm**。
- 现有 STL 包围盒尺寸约 **700 × 504 × 953 mm**（X × Y × Z）。顶点高度范围为 Z=12–965 mm，因此最高点离场景原点约 965 mm，模型自身高度约 953 mm。
- 已完成头部、身壳、底座与面部、屏幕、灯带等外观细节；未完成手臂和脚，也未设计壁厚、安装孔、支撑件或维修开口。
- OBJ/STL 为网格，不是 STEP 实体或可直接编辑草图特征的 Fusion 参数化模型。装饰件仍可能相互重叠，尚未布尔合并成可制造壳体。
- 骨架参考标注总高约 **1600 mm**、肩部 **600 mm minimum**、底部结构高度 **200 mm minimum**。这些是参考图上的标注，与现有外观尺寸尚未协调，不能据此认为外壳已适配骨架。

## 重现建模与导出

使用 Blender 5.3.0 制作；脚本直接使用 Blender 自带 `bpy`，不需要第三方建模插件。以下命令在仓库根目录执行，`blender` 需要能从命令行调用，或替换为本机可执行文件路径。

```shell
# 重建模型并生成两张渲染图；会覆盖仓库中同名输出，先备份手工修改
blender --background --factory-startup --python build_robot.py

# 从已保存的 Blender 模型导出 OBJ/STL，并检查底部最大宽度
blender --background --factory-startup --python export_fusion.py
```

`build_robot.py` 生成 `models/` 与 `assets/renders/` 下的文件；`export_fusion.py` 读取已保存的模型，生成 `exports/fusion/`。Blender 内存中未保存的改动不会进入导出。生成脚本记录程序化建模的基线；若后续手工编辑 `.blend`，需要另行同步脚本，脚本不会自动捕获这些操作。

Fusion 中使用 **插入 → 插入网格（Insert Mesh）**，单位选择 **毫米（mm）**，检查底部宽度是否为 700 mm。当前完整 STL 含 212,048 个三角形，直接转换实体前应评估减面或按功能曲面重建。

## 资料说明

设计方向、手绘、候选方案、废案、骨架参考及投票截图由设计者提供。设计者说明外观融入部分“诺丁鸭”元素；本仓库记录这一设计来源，不将其表述为学校官方授权产品。概念图用于方案表达，不能作为实物制作或机构验证的证据。

Blender 程序化建模、渲染、格式导出和文档整理由设计者借助 Codex 完成。9 份原始设计资料仅调整存放路径与文件名，图片内容未改动；原文件名与 SHA-256 记录见 [资料清单](docs/asset-manifest.json)。骨架参考的具体作者与版本尚未记录，故按“参考资料”保留。
