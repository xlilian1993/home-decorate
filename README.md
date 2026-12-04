# 嘉华天珺 99㎡ 中户住宅展示模型

用浏览器打开 [index.html](model/index.html)，拖动可旋转，滚轮可缩放，也可切换俯视、调整剖切高度，或选择一个房间放大查看。页面可离线使用。[DAE 模型](model/apartment-99sqm.dae) 可导入 SketchUp，单位为米。

几何尺寸按[原始户型图](references/floor-plan.png)的南向 9.8 米面宽校准。家具布置和配色参考[样板房实拍](https://www.xiaohongshu.com/explore/6aed324d000000002b00022d)，各空间视图标有对应的视频时间。室内净高暂按 2.80 米，门窗高度与家具尺寸仍为估算。

![轴测预览](model/axonometric-preview.png)

## 修改和重建

房间、墙体和家具的坐标在 `src/build.py` 中。修改网页交互可编辑 `src/ui.html`，修改渲染效果可编辑 `src/render.js`。网页与预览共用同一套渲染代码。

安装 Python 3、Node.js 和 ImageMagick 7 后，在仓库根目录运行以下命令，即可重新生成 HTML、DAE 和 PNG 文件。

```sh
python3 src/build.py
```
