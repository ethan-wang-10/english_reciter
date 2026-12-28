# 上海五四学制五年级上册英语

[上海教育出版社](https://www.seph.com.cn/textbook)的新版《英语》五年级上册与 U2 Traditional games、U3 Amazing plants 相符。教材的审核年份不等于出版日期，这里不推断具体印次。期中按 U1-U4，期末按 U5-U10 组织练习。

## 教参核对记录

从[教师专业发展知识服务网](https://www.iseph.com/)选择“小学、英语、五年级”。本次登录可读的《英语 教学参考资料》有 29 个阅读器页面，含封面和 U1 正文 28 页。《英语 练习部分》可读 9 个页面，覆盖 U1。数字教材有 101 个阅读器页面。下表使用书内印刷页码。

U1 核对了教参第 1-2 页的单元目标与内容概览、第 7-8 页的活动安排、第 27-28 页的照片日记和自评，以及配套练习中的 ph、社团海报与比较级。复习按读海报、选社团、解决困难、记日记展开。U2-U10 依据数字教材目录、各单元 Find the rule、项目及第 89-91 页 Words to use。语音按各单元所在板块归纳，课本用词与辅助表达共同服务于练习。未把辅助表达列作学校默写要求。

| 单元 | 课本页 | 主要语言任务 | 发音线索与应用 |
| --- | --- | --- | --- |
| U1 Clubs in our school | 9-16 | be going to、because、easy 和 easier | ph，照片日记 |
| U2 Traditional games | 17-24 | 祈使句和同伴协作 | ar，示范游戏 |
| U3 Amazing plants | 25-32 | look like、主谓一致和部位功能 | ow、ou，植物海报 |
| U4 Together with animals | 33-40 | feel、look、taste 后接形容词 | ear、ere、air，观察日记 |
| U5 Seeing a doctor | 41-48 | 描述症状，Don’t 加动词原形，区分建议和提醒 | c、ce、ss，健康卡 |
| U6 Try my best | 49-56 | was 和 were，描述过去与现在的变化 | fr、pr、tr，给未来自己的信 |
| U7 Great scientists | 57-64 | 姓名后补充身份，区分身份和贡献 | fl、pl，科学家小册子 |
| U8 Useful inventions | 65-72 | It’s important to do，按问题说明用途 | or，设计发明广告 |
| U9 Using computers | 73-80 | as ... as，按数据比较 | ck，电脑小测验 |
| U10 A greener life | 81-88 | a good way to do，短语动词中的代词 | oy，绿色生活小册子 |

## 构建和兼容

每卷 40 题，其中听力 10、语法填空 12、句型转换 8、阅读 10。每段朗读两遍，中间隔 2 秒。网页和 PDF 使用相同的 JSON。单元末尾标有 `self_check` 的块按顺序包含自测和核对提示。手册将提示收在末页。

```sh
python3 scripts/build_builtin_exam_materials.py --source builtin_exams/shanghai-grade5-term1-midterm.json --source builtin_exams/shanghai-grade5-term1-final.json
python3 scripts/build_builtin_exam_audio.py --source builtin_exams/shanghai-grade5-term1-midterm.json --source builtin_exams/shanghai-grade5-term1-final.json
```

听力使用 macOS 离线语音 Samantha。试题、示例和录音均为自编。公开文件使用版本化名称，保留旧资源供已有答卷和错题回放。重新制作时先在独立工作目录核对输出，只发布内容发生变化的新文件。
