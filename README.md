README.md
# Gaussian Log Parser

一个面向计算化学输出文件的 Python 解析工具 Demo。

本项目支持批量读取 Gaussian `.log` 文件，自动判断计算是否正常结束，并提取最终 SCF 能量，最后将结果整理为表格并导出为 CSV 文件。项目适合用于计算化学任务中的结果整理、批量检查和数据分析前处理。

## 1. 项目背景

在计算化学研究中，Gaussian 输出文件通常包含大量文本信息，例如计算过程、SCF 能量、轨道信息、优化状态和最终结果。  
当计算任务数量较多时，手动打开每个 `.log` 文件查找结果效率较低，也容易出错。

本项目尝试使用 Python 对 Gaussian 输出文件进行自动化解析，减少人工整理计算结果的时间。

## 2. 项目功能

- 批量读取文件夹中的 Gaussian `.log` 文件
- 判断计算是否正常结束
- 提取最终 SCF 能量
- 将解析结果整理为 pandas DataFrame
- 导出 CSV 结果表
- 提供 Streamlit 页面 Demo，方便可视化展示结果
## 运行效果

### Streamlit 页面

![app_home](screenshots/app_home.png)

### 解析结果表格

![result_table](screenshots/result_table.png)

## 3. 技术栈

- Python
- re 正则表达式
- pathlib
- pandas
- Streamlit

## 4. 项目结构

```text
gaussian-log-parser/
├── gaussian_parser.py
├── app.py
├── requirements.txt
├── README.md
├── sample_data/
│   ├── water.log
│   └── water_copy.log
├── outputs/
│   └── results.csv
├── screenshots/
└── .gitignore