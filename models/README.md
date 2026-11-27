# 模型

支持以下模型，使用 `tools/download_dependencies.py` 下载，再按项目 README 转换：

| 配置 | 上游模型 | 生成文件 |
|---|---|---|
| `mdx9482` | UVR_MDXNET_9482 | `coreml/UVR9482FP16.mlpackage` |
| `instHQ3` | UVR-MDX-NET-Inst_HQ_3 | `coreml/UVRInstHQ3FP16.mlpackage` |
| `kimVocal2` | Kim Vocal 2 | `coreml/UVRKimVocal2FP16.mlpackage` |

下载来源和 SHA-256 固定在 `../dependencies.lock.json`。

9482 和 Inst HQ 3 的 FP16 模型在 [0.1.0](https://github.com/YangZxi/aduoer-uvr/releases/tag/0.1.0)（[校验清单](releases/0.1.0.json)），Kim Vocal 2 在 [0.2.0](https://github.com/YangZxi/aduoer-uvr/releases/tag/0.2.0)（[校验清单](releases/0.2.0.json)）。下载后按固定清单校验大小和 SHA-256，再还原 `.mlpackage` 并在使用设备上编译。可使用 Swift 包的 `RemoteModelStore`，由用户手动触发下载，后续离线读取。

用 `python3 tools/prepare_model_release.py --model-dir models/coreml --output /path/to/output --tag 0.2.0` 可整理 Kim Vocal 2 的发布文件。打包既有版本时按该版本的清单选择模型。新版本需同时指定 `--tag` 和 `--model`。

上游：[TRvlvr/model_repo](https://github.com/TRvlvr/model_repo)、[sherpa-onnx 模型发布页](https://github.com/k2-fsa/sherpa-onnx/releases/tag/source-separation-models)。参数来源：[UVR 模型配置](https://github.com/TRvlvr/application_data/blob/main/mdx_model_data/model_data.json)。

权重遵循各自的许可。Kim Vocal 2 的作者确认采用 MIT 许可并允许再分发。9482 和 Inst HQ 3 的独立再分发许可目前未核实。Release 资产附带来源及许可说明。 [MODEL_NOTICES.md](MODEL_NOTICES.md)
