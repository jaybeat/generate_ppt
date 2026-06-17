# 导出为PPTX

## 安装依赖
pip install -r export/requirements.txt
playwright install chromium

## 生成截图
python export/capture.py

## 组装PPTX
python export/build_pptx.py

## 输出文件
AI占卜师_路演PPT.pptx
