# Core ML model assets

These are FP16 Core ML conversions of third-party UVR MDX weights:

| Core ML model | Original weight | Original SHA-256 |
| --- | --- | --- |
| UVR9482FP16 | UVR_MDXNET_9482.onnx | 9d78f8566fa8198065214ab628be1de966a500c57786695aa4b13e2b27a7727d |
| UVRInstHQ3FP16 | UVR-MDX-NET-Inst_HQ_3.onnx | c207b845d51dc1303c543503f6f5a8b596da5d7de97bead77b3e16ec38e8d5b3 |
| UVRKimVocal2FP16 | Kim_Vocal_2.onnx | ce74ef3b6a6024ce44211a07be9cf8bc6d87728cc852a68ab34eb8e58cde9c8b |

Original downloads: [sherpa-onnx source-separation models](https://github.com/k2-fsa/sherpa-onnx/releases/tag/source-separation-models).
Model upstream: [TRvlvr/model_repo](https://github.com/TRvlvr/model_repo).
Conversion source: [tools/convert_coreml.py at 0.2.0](https://github.com/YangZxi/aduoer-uvr/blob/0.2.0/tools/convert_coreml.py).

The project's Apache-2.0 license applies to its original code, not these weights.
The original models retain their original ownership and terms. An independent
redistribution license has not been verified for 9482 and Inst HQ 3.

## Kim Vocal 2

Kim Vocal 2 was trained by [Kimberley Jensen](https://github.com/KimberleyJensen)
and distributed through [Ultimate Vocal Remover's model repository](https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models).
The author [confirmed the MIT license applies to Kim Vocal 2 and permits redistribution](https://github.com/KimberleyJensen/Mel-Band-Roformer-Vocal-Model/issues/18#issuecomment-4296256618).
Aduoer UVR distributes a Core ML FP16 conversion of the original ONNX weights.

```text
MIT License

Copyright (c) Kimberley Jensen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

`models.json` records the SHA-256, byte count, package path and Release asset name
for each file. Reconstruct the indicated `.mlpackage` directory and compile it
on the target device with Core ML. No inference audio, access credentials or
private App data are included in these assets.
