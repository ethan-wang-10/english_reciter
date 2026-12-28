# 上海五四学制七年级上册英语

[上海教育出版社](https://www.seph.com.cn/textbook)的七年级对应上海初一。现有两张英语内置考卷继续按 Starter 与 U1-U3、U4-U6 分组。每卷 40 题，含听力 10 题，建议 50 分钟。期末卷集中复习后半册，实际校考以学校通知为准。

## 可查阅的资料

在[教师专业发展知识服务网](https://www.iseph.com/)中选择初中、英语、七年级，打开五四学制上册。本次登录可读的《英语教学参考资料》为 Starter 扫描版，阅读器共 18 页。对照了第 1-3 页目标与框架、第 8-11 页习语、英美表达和数量问答、第 12-13 页阅读归类、第 16-18 页学习策略。配套练习开放 U1 共 13 页，核对了辨音、构词、语境猜义、单元复习与行动计划。

数字教材可读 170 个阅读器页面。下表按书内印刷页码标注。U1-U6 以教材正文、目录、附录为依据，尚未见对应教参全文。试题、例句、项目示例、解析和录音均为自编。

| 模块 | 课本页 | 语言知识 | 表达与应用 |
| --- | --- | --- | --- |
| Starter | 2-11 | 词性、多义词、同音词、习语、英美表达、数量与大数 | 提取旅行信息，比较学习方法 |
| U1 Trying new things | 12-27 | 复合词、双宾语、宾语补足语 | 追问细节，叙述尝试，制订行动计划 |
| U2 Strong mind | 28-43 | 语境辨义、had better 与 need | 询问观点、记录应对困难的经过 |
| U3 Jobs | 44-59 | 职业构词、物主词、名词所有格 | 访谈职责与任职条件，编职业小词典 |
| U4 Smart home | 60-75 | 设备词组、现在完成时与一般过去时 | 表达喜好，设计设备并写短帖 |
| U5 Films | 76-91 | 比较级、最高级、词形变化 | 提出和回应请求，读排片表、写影评 |
| U6 Mountains and rivers | 92-107 | 同级比较、both、neither、all、none | 听记地名与数据，写明信片与宣传折页 |

另核对语音附录第 122-124 页、交际表达第 130-131 页、语法附录第 132-140 页及按单元编排的词表第 141-145 页。个别语音示例按课本英式读音分组。U6 不定代词的练习用明确的语义和主语避免主谓一致的可选形式引起误判。

## 构建

使用现有脚本分别生成手册、试卷和两遍朗读的听力。七上每分钟约 150 词，间隔 2 秒。

```sh
python3 scripts/build_builtin_exam_materials.py --source builtin_exams/shanghai-grade7-term1-midterm.json --source builtin_exams/shanghai-grade7-term1-final.json
python3 scripts/build_grade4_final_audio.py --source builtin_exams/shanghai-grade7-term1-midterm.json --target-wpm 150
python3 scripts/build_grade4_final_audio.py --source builtin_exams/shanghai-grade7-term1-final.json --target-wpm 150
```

使用独立工作目录构建录音。已发布内容更新时保留旧文件，为改动的音频和 PDF 使用新文件名。旧答卷和错题复习仍能读取原题和原录音。
