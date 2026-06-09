# API Card Recognition Benchmark

## Summary
- Images processed: 15/15
- Exact set matches: 9/15
- Macro precision: 0.9852
- Macro recall: 0.9621
- Macro F1: 0.9726
- Mean elapsed seconds: 28.08
- Median elapsed seconds: 28.90
- Max elapsed seconds: 37.74
- Min elapsed seconds: 21.18
- Total API calls: 30
- Approx wall-clock seconds: 1697

## Per Image
| Image | Elapsed | Calls | Baseline | API | Precision | Recall | F1 | Exact | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| scenario-1-1 | 31.20 | 2 | 15 | 15 | 1.000 | 1.000 | 1.000 | yes | - | - |
| scenario-1-2 | 26.42 | 2 | 12 | 12 | 1.000 | 1.000 | 1.000 | yes | - | - |
| scenario-1-3 | 28.75 | 2 | 12 | 12 | 0.917 | 0.917 | 0.917 | no | 实时异常检测与预测性维护 | 时序数据沉淀与运营分析 |
| scenario-1-4 | 26.16 | 2 | 12 | 12 | 1.000 | 1.000 | 1.000 | yes | - | - |
| scenario-2-1 | 21.18 | 2 | 15 | 15 | 1.000 | 1.000 | 1.000 | yes | - | - |
| scenario-2-10 | 37.74 | 2 | 15 | 14 | 1.000 | 0.933 | 0.966 | no | - | 时序数据沉淀与运营分析 |
| scenario-2-11 | 29.00 | 2 | 14 | 14 | 0.929 | 0.929 | 0.929 | no | 生成或增强文本 | 汇总文本 |
| scenario-2-2 | 28.90 | 2 | 15 | 14 | 1.000 | 0.933 | 0.966 | no | - | 时序数据沉淀与运营分析 |
| scenario-2-3 | 24.94 | 2 | 14 | 14 | 1.000 | 1.000 | 1.000 | yes | - | - |
| scenario-2-4 | 29.08 | 2 | 15 | 15 | 0.933 | 0.933 | 0.933 | no | 可视化数据 | 分析情绪 |
| scenario-2-5 | 30.98 | 2 | 12 | 12 | 1.000 | 1.000 | 1.000 | yes | - | - |
| scenario-2-6 | 22.78 | 2 | 14 | 11 | 1.000 | 0.786 | 0.880 | no | - | 全球客户洞察与精细化运营, 时序数据沉淀与运营分析, 规则引擎可与实时数据预处理 |
| scenario-2-7 | 25.44 | 2 | 14 | 14 | 1.000 | 1.000 | 1.000 | yes | - | - |
| scenario-2-8 | 29.74 | 2 | 13 | 13 | 1.000 | 1.000 | 1.000 | yes | - | - |
| scenario-2-9 | 28.90 | 2 | 13 | 13 | 1.000 | 1.000 | 1.000 | yes | - | - |

## Notes
- Requested 15 subagents, but platform thread limit required rolling execution.
- Subagents did not inherit shell API key; commands used launchctl getenv runtime injection without writing key to files.
- Accuracy is title-set comparison against native card-recognition baselines.
- wall_clock_seconds_approx is measured from first subagent spawn timestamp captured in this session to final report generation.
