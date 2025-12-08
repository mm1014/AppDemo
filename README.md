# AppDemo 自动化测试框架

## 项目简介
AppDemo 是一套基于 Appium 的安卓端关键字驱动自动化框架：从 Excel 用例读取关键字与参数，执行 UI 操作/断言，按步骤截图，并用 xlwings 自动生成带截图的测试报告。

## 目录结构（核心）
- mainflow/main.py              入口脚本：启动 Appium 会话、驱动用例、生成报告
- functions/                    关键字实现
  - base.py                     关键字调度与执行主逻辑
  - base_find_element.py        元素定位/点击/下拉选择封装
  - mobile_operation.py         滑动、键盘输入等设备操作
  - assertion.py                元素存在性与图像阈值断言
- common/                       通用组件
  - read_use_case.py            读取任务与模块 Excel，用例参数拆分
  - image_processing.py         截图、OpenCV 模板匹配、图片清理
  - report.py                   生成带统计与截图的 Excel 报告
  - server_config.py            读取 config/service.ini 配置
- config/service.ini            设备、Appium、用户配置
- testcase/                     任务与各模块的 Excel 用例（任务管理.xlsx、入库.xlsx 等）
- target_pic/                   模板图片（图像比对用）
- pic/                          运行时自动生成的截图
- reports/                      自动生成的测试报告输出
- log/appium.log                运行日志

## 环境要求
- Windows 且安装 Microsoft Excel（xlwings 依赖本地 Excel COM）。
- Python 3.8+，建议使用虚拟环境。
- 已安装并启动 Appium Server，默认地址 http://127.0.0.1:4723/wd/hub（可在 config/service.ini 中修改）。
- 安卓设备/模拟器可连接，且与 config/service.ini 中的 deviceName、platformVersion 等匹配。

## 安装依赖（示例）
```bash
pip install appium-python-client selenium xlwings opencv-python pillow requests keyboard pynput
```
如果无 GUI 或受限环境，可将 opencv-python 换为 opencv-python-headless。

## 配置说明（config/service.ini）
- [desired_caps]：deviceName、platformName、platformVersion、appPackage、appActivity
- [server_config]：serverIp（Appium 地址）
- [user_information]：user、organization（写入报告抬头）

## 用例驱动方式（Excel 关键字段）
1. 入口任务文件：testcase/任务管理.xlsx 的 sheet “任务管理” 列出要执行的模块文件名与 sheet 名。
2. 各模块 Excel（如 入库.xlsx）每行结构：
   - 序号
   - 数字关键字或函数名
   - 函数关键字
   - 参数串（用 ; 分隔，框架最多支持 5 个参数）
   - 用例描述
3. 关键字映射实现位于 functions/base.py，覆盖元素定位输入/点击、下拉选择、滑动/拖拽、图像比对点击、键盘输入（中英）、断言等；图像类关键字依赖 target_pic/ 下模板。

## 运行步骤
1) 启动 Appium Server。
2) 连接设备/模拟器，确认 `adb devices` 可识别。
3) 进入项目根目录执行：
```bash
python mainflow/main.py
```
流程：清理旧截图 → 读取 Excel 用例 → 逐步执行并截图 → 生成报告到 reports/测试报告YYYYMMDDHHMMSS.xlsx，截图存于 pic/。
4) 终端提示输入 `r` 可重跑一轮（重新初始化会话并重置计数），其他输入退出。

## 输出与日志
- 报告：reports/ 下自动生成，包含用例统计、配置摘要、步骤说明、最后三张步骤截图。
- 日志：log/appium.log
- 截图：pic/（运行时自动覆盖/新增）

## 常见问题
- OpenCV 依赖：若安装失败可尝试国内镜像或使用 opencv-python-headless。
- keyboard/pynput：某些受限环境需管理员权限；中文输入法下英文输入末尾可能自动换行，代码已提示注意。
- 注释字符集：部分源文件含早期 GBK 乱码，不影响运行；若需阅读，可另存为 UTF-8 并手工修复注释。

## 参考命令
- 查看设备：`adb devices`
- 启动脚本：`python mainflow/main.py`

