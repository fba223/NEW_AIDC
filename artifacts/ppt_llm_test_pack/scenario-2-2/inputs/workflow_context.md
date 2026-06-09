# Scenario Context

scenario_id: scenario-2-2
source_image: /Users/zhangpeng/Projects/NEW_AIDC/artifacts/scenario_images/scenario-2-2.jpg

## 标题
场景 2.2：一套消息底座贯通设备、数据平台与业务系统

## 简介
以 FlowMQ + EMQX 为统一消息底座，用一份消息流同时喂给 Kafka 分析管道、AMQP 业务系统和 MQTT 设备控制链路，终结多套 Broker 并存的碎片化局面。

## 反馈回路
告警/工单回写至消息流
