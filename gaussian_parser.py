import re
from pathlib import Path

import pandas as pd
import streamlit as st


DATA_FOLDER = Path("sample_data")
OUTPUT_FOLDER = Path("outputs")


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

    final_energy = float(matches[-1])
    return final_energy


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

st.write("当前读取路径：", str(DATA_FOLDER))

if st.button("开始解析 sample_data 文件夹"):
    results = parse_folder(DATA_FOLDER)

    if len(results) == 0:
        st.warning("sample_data 文件夹里没有找到 .log 文件。")
    else:
        df = pd.DataFrame(results)

        st.subheader("解析结果")
        st.dataframe(df)

        OUTPUT_FOLDER.mkdir(exist_ok=True)
        df.to_csv(OUTPUT_FOLDER / "results.csv", index=False)

        st.success("解析完成，结果已保存到 outputs/results.csv")

        csv_data = df.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            label="下载 CSV 结果",
            data=csv_data,
            file_name="gaussian_results.csv",
            mime="text/csv"
        )