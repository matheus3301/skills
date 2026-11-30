# Mobile links

## Link to the originating Codex chat

Use `codex://threads/<thread-id>` for Matheus's local Codex chats. Testing on his iPhone confirmed that tapping a Bark push with this URL opened the intended chat after reopening ChatGPT. The test established chat-level routing on his setup.

1. Get the live chat link with **Copy chat deep link** in Codex, or get the actual chat ID from Codex chat metadata. If several chats match, confirm which one owns the work before using its ID.
2. Put the link at the end of the Markdown body and pass the identical value as Bark's `url`. The `url` field handles the tap on the notification itself.
3. For another Codex surface, use its exact private chat link if verified on the phone. When the destination cannot be verified, keep the update in the originating chat until you can obtain its link. A public Share link creates a read-only snapshot, so use the live chat link.

If tapping ever fails on the iPhone, the same chat can be found by its exact title under Codex or Remote when the host is reachable. OpenAI documents the URI for desktop. Treat Matheus's successful Bark test as device-specific evidence.

## Sources

- [Desktop chat deep links](https://learn.chatgpt.com/docs/reference/commands#deep-links)
- [Codex on mobile](https://learn.chatgpt.com/docs/mobile)
- [Bark tap action](https://github.com/Finb/Bark/blob/master/docs/en-us/params.md#url)
- [ChatGPT shared snapshots](https://learn.chatgpt.com/docs/use-chatgpt)
