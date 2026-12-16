# TranslatorLAB · Model registry

[Suggest a model with a link](https://github.com/TranslatorLab/Models/issues/new?template=model.yml) · [Approved example](approved/hy-mt2-1-8b-q4-k-m.json) · [Signed catalog](https://github.com/TranslatorLab/Models/releases/latest/download/catalog.json)

Know a faster model, a better translation for your language, or a model that runs on smaller GPUs? Send a public model card or a download link. You can contribute without knowing how to code. Please share a short, original test sentence and the expected translation. Never post credentials, private conversations, copyrighted game scripts or personal files.

如果你发现更快、更省显存或某个语种表现更好的模型，欢迎通过上面的链接提交。只提供公开模型地址也可以。请说明语言方向和改进之处，尽量使用自己写的例句。

## Contributing

* **Suggestion** — Open an issue with a model card, license and the language pair. Include hardware, speed, memory and examples if available.
* **Manifest** — Copy the approved JSON example into `proposals/<id>.json`. Run `python validate.py proposals/<id>.json` and open a pull request. Python 3.10 or later is sufficient.
* **Weights** — Use an immutable Hugging Face revision or a GitHub release asset. Maintainers can mirror files in this repository’s releases only when redistribution is permitted. Each GitHub asset must be under 2 GiB. Keep weights out of Git. No gated or expiring URLs.
* **New inference format** — Open a design issue describing the prompt, architecture and runtime. The maintainer must add and test a compatible adapter before the new format can be listed.

## Model API v1

The public interface is a read-only JSON catalog over HTTPS. An entry describes one complete GGUF file. Use the exact fields in the example. Id is a stable lowercase slug. Increase Revision whenever bytes change. Author and License are short public identifiers. Languages lists recommended language codes or multilingual. Bytes and Sha256 refer to the complete file. Urls lists up to four byte-identical download sources in priority order. The first adapter, hy-mt2-gguf-v1, requires compatible HY-MT2 prompts, tokenizer and local inference support. A GGUF extension alone does not establish compatibility.

GET the signed catalog linked above. Payload and Signature are Base64. Verify the DER ECDSA P-256 signature over the ASCII domain `TranslatorLAB models v1`, a single LF byte and the decoded payload with SHA-256. The payload contains Version, Serial and Models. Pin the trusted key in the consuming app. Model files use HTTP range requests for resuming. Verify size and SHA-256 before offering a trial. Never execute shell commands from submissions.

## Review and credit

A proposal or a merged PR cannot initiate a client download. A maintainer checks provenance and license, verifies bytes, tests translation quality on the proposed language pair and evaluates memory and speed. Only separately reviewed, signed catalogs are consumed by the app. Users choose whether to download and test a model. Local imports remain available.

Tell us whether you want public credit under a chosen alias. Please use a privacy-safe GitHub identity if you prefer anonymity. Submissions carry no automatic payment commitment. Any funded work requires an agreement before work begins.
## Public adapter source

[ChatAdapter.cs](adapter/ChatAdapter.cs) is the client adapter used for optional API sessions. It compiles with .NET 8 and uses no third-party libraries. Run the offline contract checks with `dotnet run --project adapter`. The tests use a fake response and require no API key. Please submit changes to the adapter with fake-response tests. Approved code ships with a signed app update. The client never downloads a DLL or executable from a proposal.

* Enter a **base URL**, a **model ID** and an optional bearer key for a compatible server. The adapter appends `/chat/completions`. For example, use `http://127.0.0.1:11434/v1` for [Ollama](https://docs.ollama.com/api/openai-compatibility) with an installed local model, or `https://api.openai.com/v1` for a compatible [OpenAI model](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create). API access and charges depend on your provider.
* A gateway such as [LiteLLM](https://docs.litellm.ai/docs/) can translate provider-specific protocols. Only connect to hosts you trust. A local gateway may forward data to other providers.
* The button starts one game session with explicit consent. A request limit counts translation calls, not tokens or money. Keys stay in memory. The provider may retain submitted text. Do not use private material.
* To add a provider, implement ITextAdapter. Preserve formatting, respect cancellation, bound output, prevent secret logging and test errors without real keys. Command execution and agent tools are outside this protocol. A Codex CLI account is not an API key.

## Helping maintain this project

Review proposals, test specific language pairs or reproduce a compatibility report with synthetic text. Keep provider-specific formatting inside an adapter. Please include new offline tests and compatibility notes in every adapter pull request. No access to release credentials is required.

## Code license

Copyright TranslatorLAB contributors. The original adapter source and validate.py is licensed under [GPL-3.0-only](LICENSE), without warranty. Mark modified versions and provide the corresponding source when redistributing as required by the license. This grant does not cover third-party models, data or branding. Forks may identify their origin without implying official endorsement.
