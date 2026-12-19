# Private Vultr pilot | Open WebUI and Ollama

19 December 2026 · Open WebUI 0.14.3 · Ollama 0.40.24 · `qwen3.5:2b` Q8_0

This is a single-user CPU trial on one vCPU with 7.2 GiB RAM. The [community server study](README.md) covers a larger machine. Keep one generation active at a time. The pilot has roughly 2 GiB of disk free, so check disk space before downloading anything else.

## Connecting

Use the existing authorised SSH login. Substitute your SSH destination and the absolute path to the service account's private socket.

```sh
ssh -a -N -o ExitOnForwardFailure=yes -L 127.0.0.1:3080:/home/USER/.local/opt/oldcamp-webui/run/webui.sock USER@HOST
```

Leave that terminal open and use [the local browser address](http://127.0.0.1:3080). The host and origin checks expect exactly that address. Sign in with your own credentials and authenticator. Keep the socket private, registration closed and Ollama on loopback. Do not share the SSH login or publish port 11434. The user services start with the server login session.

## A greeting fails with “the prompt is longer than the context length”

**First, refresh the page, start a new chat and resend the message.** A failed turn can retain the old error. If a new conversation also fails, check the saved model settings below.

In this pilot even “hey what's up” failed. Open WebUI accepted the chat request with HTTP 200, then Ollama returned HTTP 400 on `/api/chat`. Browser sessions enabled native built-in tool instructions that consumed the small context window. A bare API request without a browser session had passed the original smoke test. The browser request reproduced the failure.

### Working WebUI defaults

| Setting | Value | Reason |
|---|---|---|
| Function calling | `legacy` | Skips automatic native tool instructions on ordinary browser chats. Tools and code execution remain disabled. |
| Context length | `num_ctx = 4096` | Increases the room for prompt, history and reply above the initial 2,048 tokens. |
| Thinking | `think = false` | Reduces time spent generating reasoning on the single CPU core. |

Open WebUI persists these settings under `models.default_params`. On this installation an existing empty object took precedence over the environment. **Changing only the environment and restarting did not fix the error.** Apply the values to the saved defaults as well, preserving unrelated settings. Check for model or chat overrides if only one conversation fails. The matching systemd environment file entry for a fresh installation is

```ini
DEFAULT_MODEL_PARAMS='{"function_calling":"legacy","think":false,"num_ctx":4096}'
```

The change applies to WebUI requests. Direct Ollama clients retain the server's 2,048-token default unless they supply their own context size.

### Verification on the server

```sh
systemctl --user is-active oldcamp-webui ollama
curl -fsS --unix-socket "$HOME/.local/opt/oldcamp-webui/run/webui.sock" http://127.0.0.1:3080/health
ollama ps
journalctl --user -u oldcamp-webui --since '5 minutes ago' --no-pager | grep -F 'prompt is longer'
```

Run `ollama ps` during or immediately after a browser reply. Expect 100% CPU inference with context 4096. The model unloads after two idle minutes. A healthy endpoint alone does not verify generation.

The isolated test used an authenticated browser-style session with no request-level settings. Both streamed and non-streamed greetings returned text after the change. The streamed test also verified the completed assistant message in chat history. If a long conversation reaches the limit again, summarise it into a fresh chat before increasing memory use.
