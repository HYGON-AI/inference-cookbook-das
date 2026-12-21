<div align="center">

![inference-cookbook-das Logo](./assets/logo.svg)

</div>


## 📖 简介

本仓库整理了在 HCU 硬件上部署、调优和运行 AI 模型的经验与最佳实践，涵盖：

- **大语言模型 (LLM)** — 文本生成、对话、代码补全等
- **多模态模型 (VLM)** — 视觉语言模型、图像生成、语音识别等
- **全模态模型 (Omni)** — 文本+图像+音频统一理解与生成

## 🐳 Docker 镜像列表

[查看推荐 Docker 镜像及拉取命令](docs/model-deployment/docker_images.md)

## 📋 模型列表

✅ 已验证 &nbsp;|&nbsp; 🚧 开发中 &nbsp;|&nbsp; `-` 暂未验证

仅列出已有部署文档的模型，并按文档中的硬件配方标注；同一厂商内按发布时间从新到旧排列。

<table>
  <thead>
    <tr>
      <th scope="col" align="center">厂商</th>
      <th scope="col" align="left">模型</th>
      <th scope="col" align="left">框架</th>
      <th scope="col" align="center">K100_AI</th>
      <th scope="col" align="center">BW100</th>
      <th scope="col" align="center">BW1000</th>
      <th scope="col" align="center">BW1100</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="28" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/620760a26e3b7210c2ff1943/-s1gyJfvbE1RgO5iBeNOi.png" height="40" alt=""/><br/>Qwen</td>
      <td rowspan="2">Qwen3.8</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.8.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.8.md#qwen38-27b-bf16-vllm-0281-bw100-64g-2x-tp2-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.8.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen3.8.md#qwen38-flash-next-bf16-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.8.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.8.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.8.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.8.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.8.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Qwen3.6</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.6.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.6.md#qwen36-27b-bf16-vllm-0281-bw100-64g-2x-tp2-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.6.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen3.6.md#qwen36-35b-a3b-bf16-vllm-0281-bw1000-64g-2x-tp2ep2-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.6.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.6.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.6.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.6.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.6.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Qwen3.5</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.5.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen3.5.md#qwen35-35b-a3b-bf16-vllm-0281-bw1000-64g-2x-tp2ep2-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.5.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.5.md">✅</a></td>
    </tr>
    <tr>
      <td>Qwen3-ASR</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-asr.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-asr.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen3-asr.md#qwen3-asr-06b-hf-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-asr.md">✅</a></td>
    </tr>
    <tr>
      <td>Qwen3-ForcedAligner</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-forcedaligner.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Qwen3-TTS</td>
      <td>vLLM-Omni</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-tts.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-tts.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang-Omni</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center">🚧</td>
      <td align="center">🚧</td>
    </tr>
    <tr>
      <td rowspan="2">Qwen3-VL</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-vl.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen3-vl.md#qwen3-vl-4b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3-vl.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3-vl.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Qwen3-Next</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-k100_ai-64g-4x-tp4-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-bw100-64g-4x-tp4-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-bw1000-64g-4x-tp4-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md#qwen3-next-80b-a3b-instruct-fp16-vllm-0281-bw1100-96g-4x-tp4-mlx">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3-next.md#qwen3-next-80b-a3b-instruct-bf16-sglang-0518-k100_ai-64g-4x-tp4-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3-next.md#qwen3-next-80b-a3b-instruct-bf16-sglang-0518-bw100-64g-4x-tp4-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3-next.md#qwen3-next-80b-a3b-instruct-bf16-sglang-0518-bw1000-64g-4x-tp4-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3-next.md#qwen3-next-80b-a3b-instruct-bf16-sglang-0518-bw1100-144g-4x-tp4-mlx">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Qwen3-Coder</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen3.md#qwen3-coder-480b-a35b-instruct-w8a8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center">🚧</td>
      <td align="center">🚧</td>
    </tr>
    <tr>
      <td rowspan="2">Qwen3</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen3.md#qwen3-8b-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen3.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen3.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">QwQ</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwq.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwq.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwq.md">✅</a><br/><a href="docs/model-deployment/vllm/qwq.md#qwq-32b-fp16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwq.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/qwq.md#qwq-32b-bf16-sglang-0518-k100_ai-64g-4x-tp4-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwq.md#qwq-32b-bf16-sglang-0518-bw100-64g-2x-tp2-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwq.md#qwq-32b-bf16-sglang-0518-bw1000-64g-2x-tp2-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwq.md#qwq-32b-bf16-sglang-0518-bw1100-144g-2x-tp2-mlx">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Qwen2.5-VL</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.5-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.5-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.5-vl.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen2.5-vl.md#qwen25-vl-32b-instruct-bf16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.5-vl.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">🚧</td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen2.5-vl.md#qwen25-vl-72b-instruct-bf16-sglang-0518-bw100-64g-8x-tp8-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen2.5-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/qwen2.5-vl.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Qwen2.5</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.5.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen2.5.md#qwen25-14b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.5.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="2">Qwen2-VL</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2-vl.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2-vl.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen2-vl.md#qwen2-vl-2b-instruct-bf16-vllm-0281-bw1000-64g-1x-tp1-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2-vl.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="2">Qwen2-72B</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.md">✅</a><br/><a href="docs/model-deployment/vllm/qwen2.md#qwen2-72b-instruct-bf16-vllm-0281-bw1000-64g-4x-tp4-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/qwen2.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="2" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/662e1f9da266499277937d33/fyKuazRifqiaIO34xrhhm.jpeg" height="40" alt=""/><br/>InclusionAI</td>
      <td rowspan="2">Ling-1T</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/ling-1t.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="10" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/6538815d1bdb3c40db94fbfa/xMBly9PUMphrFVMxLX4kq.png" height="40" alt=""/><br/>DeepSeek</td>
      <td rowspan="2">DeepSeek-V4</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v4.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v4.md">✅</a><br/><a href="docs/model-deployment/vllm/deepseek-v4.md#deepseek-v4-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v4.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">🚧</td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-v4.md#deepseek-v4-flash-0731-channel-int8-w8a8-int8-w8a8-sglang-0518-bw100-64g-8x-dp8ep8-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-v4.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-v4.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">DeepSeek-V3.2</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v3.2.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v3.2.md">✅</a><br/><a href="docs/model-deployment/vllm/deepseek-v3.2.md#deepseek-v32-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v3.2.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-v3.2.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-v3.2.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">DeepSeek-V3.1</td>
      <td>vLLM</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center">🚧</td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v3.1.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center">🚧</td>
      <td align="center">🚧</td>
    </tr>
    <tr>
      <td rowspan="2">DeepSeek-R1</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-r1.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-r1.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-r1.md">✅</a><br/><a href="docs/model-deployment/vllm/deepseek-r1.md#deepseek-r1-bf16-bf16-vllm-0281-bw1000-64g-32x-tp32ep32-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-r1.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-r1.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-r1.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-r1.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-r1.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">DeepSeek-V3</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v3.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v3.md">✅</a><br/><a href="docs/model-deployment/vllm/deepseek-v3.md#deepseek-v3-w4a8-v2-int4-w4a8-vllm-0281-bw1000-64g-8x-tp8-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/deepseek-v3.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-v3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/deepseek-v3.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="15" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/62dc173789b4cf157d36ebee/i_pxzM2ZDo3Ub-BEgIkE9.png" height="40" alt=""/><br/>Z.ai</td>
      <td rowspan="2">GLM-5.3-Flash</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.3.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.3.md#glm-53-flash-w4a8-int4-int4-w4a8-sglang-0518-bw1000-64g-17x-cp8ep8dp8ep8-shcasf_b075">✅ shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.3.md#glm-53-flash-channel-fp8-w8a8-fp8-w8a8-sglang-0518-bw1100-96g-25x-cp8ep8dp16ep16-mlx">✅</a><br/><a href="docs/model-deployment/sglang/glm-5.3.md#glm-53-flash-w8a8-int8-int8-w8a8-sglang-0518-bw1100-144g-8x-dp8ep8-mlx">INT8 IFB</a><br/><a href="docs/model-deployment/sglang/glm-5.3.md#glm-53-flash-w8a8-int8-int8-w8a8-sglang-0518-bw1100-96g-25x-cp8ep8dp16ep16-mlx">INT8 EPD</a><br/><a href="docs/model-deployment/sglang/glm-5.3.md#glm-53-flash-w4a8-int4-int4-w4a8-sglang-0518-bw1100-96g-17x-cp8ep8dp8ep8-mlx">INT4 EP8</a></td>
    </tr>
    <tr>
      <td rowspan="2">GLM-5.3</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.3.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.3.md">✅</a><br/><a href="docs/model-deployment/vllm/glm-5.3.md#glm-53-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.3.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.3.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">GLM-5.2</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.2.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.2.md">✅</a><br/><a href="docs/model-deployment/vllm/glm-5.2.md#glm-52-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.2.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.2.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.2.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">GLM-5.1</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.1.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.1.md">✅</a><br/><a href="docs/model-deployment/vllm/glm-5.1.md#glm-51-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.1.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.1.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.1.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">GLM-5</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.md">✅</a><br/><a href="docs/model-deployment/vllm/glm-5.md#glm-5-channel-int4-w4a8-int4-w4a8-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-5.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-5.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">GLM-4.7</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm4.7.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm4.7.md#glm-47-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-8x-tp8-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm4.7.md">✅</a><br/><a href="docs/model-deployment/vllm/glm4.7.md#glm-47-bf16-vllm-0281-bw1000-64g-16x-tp16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm4.7.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center">🚧</td>
      <td align="center"><a href="docs/model-deployment/sglang/glm4.7.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">GLM-4-32B-0414</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-4.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-4.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-4.md">✅</a><br/><a href="docs/model-deployment/vllm/glm-4.md#glm-4-32b-0414-bf16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/glm-4.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-4.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-4.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/glm-4.md">✅</a></td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>CogVideoX</td>
      <td>Diffusers</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/diffusion/cogvideox.md#文生视频">✅</a></td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="6" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/5dd96eb166059660ed1ee413/Lp3m-XLpjQGwBItlvn69q.png" height="40" alt=""/><br/>Tencent</td>
      <td rowspan="2">Hy4</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/hy4.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/hy4.md#hy4-preview-channel-int4-w4a8-int4-w4a8-sglang-0518-bw1000-64g-48x-pp2cp8ep8dcp4dp8ep16">✅</a></td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="2">Hy3</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/hy3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/hy3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/hy3.md">✅</a><br/><a href="docs/model-deployment/vllm/hy3.md#hy3-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/hy3.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/hy3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/hy3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/hy3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/hy3.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">HunyuanImage-3.0</td>
      <td>vLLM-Omni</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/hunyuanimage-3.0.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang-Omni</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="10" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/641c1e77c3983aa9490f8121/X1yT2rsaIbR9cdYGEVu0X.jpeg" height="40" alt=""/><br/>Moonshot AI</td>
      <td rowspan="2">Kimi-K3</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k3.md#kimi-k3-channel-int4-w4a8-int8-w8a8-int4-w4a8--int8-w8a8-vllm-0281-bw1100-144g-16x-tp16-mlx">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/kimi-k3.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Kimi-K2.7-Code</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.7.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.7.md">✅</a><br/><a href="docs/model-deployment/vllm/kimi-k2.7.md#kimi-k27-code-int4-w4a16-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.7.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/kimi-k2.7.md#kimi-k27-code-int4-w4a16-sglang-0518-bw1000-64g-16x-pp2tp8-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/kimi-k2.7.md#kimi-k27-code-int4-w4a16-sglang-0518-bw1100-144g-8x-tp8-mlx">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Kimi-K2.6</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.6.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.6.md">✅</a><br/><a href="docs/model-deployment/vllm/kimi-k2.6.md#kimi-k26-int4-w4a16-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.6.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/kimi-k2.6.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/kimi-k2.6.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Kimi-K2.5</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.5.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.5.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/kimi-k2.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/kimi-k2.5.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">Kimi-K2</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/kimi-k2.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/kimi-k2.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="8" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/676e38ad04af5bec20bc9faf/dUd-LsZEX0H_d4qefO_g6.jpeg" height="40" alt=""/><br/>MiniMax</td>
      <td rowspan="2">MiniMax-H3</td>
      <td>vLLM-Omni</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center">🚧</td>
      <td align="center">🚧</td>
    </tr>
    <tr>
      <td>SGLang Diffusion</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/minimax-h3.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/minimax-h3.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">MiniMax-M3</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/minimax-m3.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/minimax-m3.md">✅</a><br/><a href="docs/model-deployment/vllm/minimax-m3.md#minimax-m3-bf16-vllm-0281-bw1000-64g-16x-tp16ep16-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/minimax-m3.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/minimax-m3.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">MiniMax-M2.7</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/minimax-2.x.md#minimax-m27-channel-fp8-w8a8-fp8-w8a8-vllm-0281-bw1100-96g-8x-tp8ep8-mlx">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/minimax-m2.7.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">MiniMax-M2.5</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/minimax-2.x.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/minimax-2.x.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/minimax-2.x.md">✅</a><br/><a href="docs/model-deployment/vllm/minimax-2.x.md#minimax-m25-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/minimax-2.x.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/minimax-m2.5.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/minimax-m2.5.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/minimax-m2.5.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="4" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/644f7e6233ac8f46fa0b9e26/CmF2ocXhkr2UtHXgmwq7-.png" height="40" alt=""/><br/>StepFun</td>
      <td rowspan="2">Step-5-Preview</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/step5.md#step-5-preview-channel-fp8-w8a8-channel-fp8-w8a8--fp8-kv-cache-vllm-0281-bw1100-144g-8x-tp4dp2ep8-mlx">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="2">Step-3.7-Flash</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/step-3.7-flash.md">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/step-3.7-flash.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/step-3.7-flash.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="4" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/680cb7d1233834890a64acee/5w_4aLfF-7MAyaIPOV498.jpeg" height="40" alt=""/><br/>Xiaomi MiMo</td>
      <td rowspan="2">MiMo-V2.5-Pro</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/mimo-v2.5-pro.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2">MiMo-V2-Flash</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/mimo-v2-flash.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/mimo-v2-flash.md#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw100-64g-8x-tp8ep8-mlx">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/mimo-v2-flash.md">✅</a><br/><a href="docs/model-deployment/vllm/mimo-v2-flash.md#mimo-v2-flash-channel-int8-w8a8-int8-w8a8-vllm-0281-bw1000-64g-8x-tp8ep8-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/mimo-v2-flash.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center"><a href="docs/model-deployment/sglang/mimo-v2-flash.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/mimo-v2-flash.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/mimo-v2-flash.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/sglang/mimo-v2-flash.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="14" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/67b610677ea7952def8b29c6/N6jQbbeaa_FcUY-wI1dgG.png" height="40" alt=""/><br/>Wan</td>
      <td rowspan="3">Wan2.2-I2V</td>
      <td>vLLM-Omni</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/wan2.2-i2v.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/wan2.2-i2v.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>Wan-DAS</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/wan-das/wan2.2-i2v.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/wan-das/wan2.2-i2v.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="3">Wan2.2-T2V</td>
      <td>vLLM-Omni</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/wan2.2-t2v.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/wan2.2-t2v.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang Diffusion</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/sglang/wan2.2-t2v.md">✅</a></td>
    </tr>
    <tr>
      <td>Wan-DAS</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/wan-das/wan2.2-t2v.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/wan-das/wan2.2-t2v.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="3">Wan2.2-TI2V</td>
      <td>vLLM-Omni</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>SGLang Diffusion</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>Wan-DAS</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/wan-das/wan2.2-ti2v.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/wan-das/wan2.2-ti2v.md">✅</a></td>
    </tr>
    <tr>
      <td rowspan="4">Wan2.1-I2V</td>
      <td>vLLM-Omni</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>Wan-DAS</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/wan-das/wan2.1-i2v.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/wan-das/wan2.1-i2v.md">✅</a></td>
    </tr>
    <tr>
      <td>Diffusers</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/diffusion/wan2.1.md#图生视频">✅</a></td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>Wan2.1-T2V</td>
      <td>Diffusers</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/diffusion/wan2.1.md#文生视频">✅</a></td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="2" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/1664511063789-632c234f42c386ebd2710434.png" height="40" alt=""/><br/>BAAI</td>
      <td rowspan="2">BGE</td>
      <td>Infinity</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/infinity/bge-reranker-v2-minicpm-layerwise.md">✅</a></td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/bge-reranker.md#bge-reranker-v2-m3-bf16-vllm-0281-k100_ai-64g-1x-tp1-mlx">✅</a></td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/bge-reranker.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/bge-reranker.md#bge-reranker-v2-m3-bf16-vllm-0281-bw1100-96g-1x-tp1-mlx">✅</a></td>
    </tr>
    <tr>
      <td rowspan="2" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/66798ee6b2baacfd9fc927b6/pGTbOSAjnsqwwn24PiX60.png" height="40" alt=""/><br/>Stability AI</td>
      <td><a href="docs/model-deployment/diffusion/sdxl.md">Stable Diffusion XL</a></td>
      <td>Diffusers</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td><a href="docs/model-deployment/diffusion/sd1.5.md">Stable Diffusion 1.5</a></td>
      <td>Diffusers</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td align="center"><img src="assets/sand.ai.png" height="40" alt=""/><br/>Sand.ai</td>
      <td>MAGI-2-preview</td>
      <td>PyTorch</td>
      <td align="center">🚧</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/diffusion/magi-2-preview/MAGI-2-preview.md">✅</a></td>
      <td align="center">🚧</td>
    </tr>
    <tr>
      <td rowspan="3" align="center"><img src="https://cdn-avatars.huggingface.co/v1/production/uploads/5dd96eb166059660ed1ee413/WtA3YYitedOr9n02eHfJe.png" height="40" alt=""/><br/>Google</td>
      <td>Gemma-4-26B-A4B-it</td>
      <td>vLLM</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center"><a href="docs/model-deployment/vllm/gemma-4-26b-a4b.md">✅</a></td>
      <td align="center">-</td>
    </tr>
    <tr>
      <td rowspan="2">Gemma-4-31B-it</td>
      <td>vLLM</td>
      <td align="center"><a href="docs/model-deployment/vllm/gemma-4.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/gemma-4.md">✅</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/gemma-4.md">✅</a><br/><a href="docs/model-deployment/vllm/gemma-4.md#gemma-4-31b-it-bf16-vllm-0281-bw1000-64g-2x-tp2-shcasf_b075">shca(sf_b075)</a></td>
      <td align="center"><a href="docs/model-deployment/vllm/gemma-4.md">✅</a></td>
    </tr>
    <tr>
      <td>SGLang</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
      <td align="center">-</td>
    </tr>
  </tbody>
</table>

## 📄 许可证与第三方来源

本项目采用 [MIT License](LICENSE)。

仓库不直接内嵌第三方源码。文档中引用的模型、推理框架、工具和服务仍由各自项目的许可证约束，具体说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

## 🤝 贡献

欢迎提交 Issue 和 PR！详见 [CONTRIBUTING.md](CONTRIBUTING.md)。
