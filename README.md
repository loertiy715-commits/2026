# 2026

星禾電子股份有限公司 2026 年永續報告書（課堂練習）。**模擬企業、模擬報告、非真實公開聲明。**

## 假設參數

第五版有 27 項公司資料的缺漏或矛盾，由編製者以假設參數補齊。報告中以黃底與「【假設】」標示，總表見附錄 D。這些數值不是公司提供的資料。

## 檔案

- `星禾永續報告書/`：第五版報告書（PDF、Word），編製說明與查核問題（Word），以及各部門資料索取清單（Word）
- `星禾永續報告書/第一版/`、`第二版/`、`第三版/`、`第四版/`：較早的版本
- `製作程式/`：產生第五版的 Python 程式；`製作程式/第一版/` 是初稿的程式，第二至四版的程式在 Git 歷史紀錄中

教師提供的資料包 PDF 沒有放進這個公開儲存庫。

## 重新產生報告書

需要 LibreOffice、Noto Sans CJK 字型（Ubuntu 套件 `fonts-noto-cjk`），以及 Python 套件 `python-docx matplotlib pymupdf pillow fonttools`。

在 `製作程式/` 內執行：

```bash
python3 figs.py && bash build.sh && python3 chk.py && python3 marks_chk.py && python3 comp.py
```

`out.docx`、`out.pdf` 是報告書，`comp.docx` 是編製說明與查核問題。執行 `python3 request.py` 會產生各部門資料索取清單 `request.docx`。內容在 `body.py`，查核問題與假設參數在 `q.py`。
