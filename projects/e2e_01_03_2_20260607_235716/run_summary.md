# E2E Run Summary

run_dir: /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716
validated_at: 2026-06-08T01:14:39
timing_source: artifact_mtime_proxy
overall_started_at: 2026-06-08T00:10:08
overall_finished_at: 2026-06-08T01:12:07
overall_wall_clock_seconds: 3719.0
scenarios: 15
PASS: 13
PARTIAL: 2
FAILED: 0

Sub-agent API did not expose exact spawn/finish timestamps. started_at/finished_at/duration_seconds are proxy timings from first required artifact mtime to last required artifact mtime per scenario; batch and overall durations are derived from those proxy timestamps.

## Image2 Replacement Run

updated_at: 2026-06-08T10:13:15
scope: fallback_only
requested_size: 1792x1008
replaced_count: 13
failed_scenarios: -

## Scenario Results

| scenario | status | arch_mode | cards | products | architecture | slides | duration_seconds | issues |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| scenario-1-1 | PASS | image2 | 15 | 23 | 1792x1008 | 8 | 265.8 | - |
| scenario-1-2 | PARTIAL | image2 | 12 | 17 | 1024x1024 | 8 | 508.8 | architecture_size_1024x1024 |
| scenario-1-3 | PASS | image2 | 12 | 19 | 1792x1008 | 8 | 539.4 | - |
| scenario-1-4 | PASS | image2 | 12 | 19 | 1792x1008 | 8 | 560.5 | - |
| scenario-2-1 | PASS | image2 | 15 | 19 | 1792x1008 | 8 | 519.9 | - |
| scenario-2-2 | PASS | image2 | 15 | 18 | 1792x1008 | 8 | 341.6 | - |
| scenario-2-3 | PASS | image2 | 14 | 18 | 1792x1008 | 8 | 390.7 | - |
| scenario-2-4 | PASS | image2 | 15 | 22 | 1792x1008 | 8 | 472.5 | - |
| scenario-2-5 | PASS | image2 | 12 | 17 | 1792x1008 | 8 | 299.6 | - |
| scenario-2-6 | PASS | image2 | 14 | 23 | 1792x1008 | 8 | 362.7 | - |
| scenario-2-7 | PASS | image2 | 14 | 22 | 1792x1008 | 8 | 417.1 | - |
| scenario-2-8 | PASS | image2 | 13 | 15 | 1792x1008 | 8 | 284.5 | - |
| scenario-2-9 | PASS | image2 | 13 | 17 | 1792x1008 | 8 | 278.7 | - |
| scenario-2-10 | PARTIAL | image2 | 15 | 24 | 1024x1024 | 8 | 662.4 | architecture_size_1024x1024 |
| scenario-2-11 | PASS | image2 | 14 | 21 | 1792x1008 | 8 | 426.0 | - |

## Image2 Regeneration Details

| scenario | status | requested | image_size | seconds | ppt_media | log |
|---|---:|---:|---:|---:|---|---|
| scenario-1-1 | image2_replaced | 1792x1008 | 1792x1008 | 69.9 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-1/artifacts/architecture_image2_regeneration_log.json |
| scenario-1-3 | image2_replaced | 1792x1008 | 1792x1008 | 85.8 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-3/artifacts/architecture_image2_regeneration_log.json |
| scenario-1-4 | image2_replaced | 1792x1008 | 1792x1008 | 121.4 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-1-4/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-1 | image2_replaced | 1792x1008 | 1792x1008 | 72.8 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-1/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-2 | image2_replaced | 1792x1008 | 1792x1008 | 123.0 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-2/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-3 | image2_replaced | 1792x1008 | 1792x1008 | 128.2 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-3/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-4 | image2_replaced | 1792x1008 | 1792x1008 | 77.7 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-4/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-5 | image2_replaced | 1792x1008 | 1792x1008 | 86.5 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-5/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-6 | image2_replaced | 1792x1008 | 1792x1008 | 73.1 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-6/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-7 | image2_replaced | 1792x1008 | 1792x1008 | 87.0 | ppt/media/image-6-1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-7/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-8 | image2_replaced | 1792x1008 | 1792x1008 | 80.1 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-8/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-9 | image2_replaced | 1792x1008 | 1792x1008 | 83.8 | ppt/media/image-6-1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-9/artifacts/architecture_image2_regeneration_log.json |
| scenario-2-11 | image2_replaced | 1792x1008 | 1792x1008 | 75.5 | ppt/media/image1.png | /Users/zhangpeng/Projects/NEW_AIDC/projects/e2e_01_03_2_20260607_235716/scenario-2-11/artifacts/architecture_image2_regeneration_log.json |

## Execution Batches

| batch | scenarios | started_at | finished_at | duration_seconds |
|---:|---|---|---|---:|
| 1 | scenario-1-1, scenario-1-2, scenario-1-3 | 2026-06-08T00:10:08 | 2026-06-08T00:21:24 | 676.0 |
| 2 | scenario-1-4, scenario-2-1, scenario-2-2 | 2026-06-08T00:19:16 | 2026-06-08T00:31:50 | 754.0 |
| 3 | scenario-2-3, scenario-2-4, scenario-2-5 | 2026-06-08T00:34:55 | 2026-06-08T00:44:44 | 589.0 |
| 4 | scenario-2-6, scenario-2-7, scenario-2-8 | 2026-06-08T00:46:24 | 2026-06-08T00:54:22 | 478.0 |
| 5 | scenario-2-9, scenario-2-10, scenario-2-11 | 2026-06-08T00:56:49 | 2026-06-08T01:12:07 | 918.0 |
