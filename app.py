import re
from pathlib import Path
import pandas as pd
import streamlit as st
# app.py
# 作用：Gaussian Log Parser 的 Streamlit 网页版
# 功能：上传或读取 .log 文件，展示解析结果，并下载 CSV
# 后台逻辑来自 Gaussian 输出文件解析函数

def read_file(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    return text


def is_normal_termination(text):
    return "Normal termination" in text


def extract_energy(text):
    pattern = r"SCF Done:\s+E\([A-Z]+\)\s+=\s+(-?\d+\.\d+)"

    matches = re.findall(pattern, text)

    if len(matches) == 0:
        return None

    return float(matches[-1])


def parse_one_file(file_path):
    text = read_file(file_path)

    result = {
        "filename": Path(file_path).name,
        "normal": is_normal_termination(text),
        "energy": extract_energy(text),
    }

    return result


def parse_folder(folder_path):
    folder = Path(folder_path)

    log_files = list(folder.glob("*.log"))

    results = []

    for log_file in log_files:
        result = parse_one_file(log_file)
        results.append(result)

    return results


st.title("Gaussian 输出文件解析工具")

st.write("这个页面会自动读取 `sample_data` 文件夹里的所有 `.log` 文件，并提取最终能量。")

if st.button("开始解析 sample_data 文件夹"):
    results = parse_folder("sample_data")

    if len(results) == 0:
        st.warning("当前文件夹没有找到 .log 文件。")
    else:
        df = pd.DataFrame(results)

        st.subheader("解析结果")
        st.dataframe(df)

        csv_data = df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            label="下载 CSV 结果",
            data=csv_data,
            file_name="gaussian_results.csv",
            mime="text/csv"
        )