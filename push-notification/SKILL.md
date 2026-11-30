---
name: push-notification
description: Send Matheus a short Markdown push through Bark when he needs to see an important update or give input in Codex. Choose the interruption level and link to the originating Codex chat. Also use for requested push tests.
---

# Push Notification

Use notifications to keep Matheus informed and bring him back to the originating Codex chat when his input is needed. Reuse the message format below in workflows that send him updates or requests through other channels.

## Choose when to interrupt

| Situation | Title prefix | Bark `level` |
| --- | --- | --- |
| Active high-impact incident requiring Matheus now, such as an outage causing ongoing loss | `[CRITICAL]` | `critical` |
| A decision or action needs attention soon, such as a rollback within minutes | `[URGENT]` | `timeSensitive` |
| Action needed when available, such as reviewing a change later today | `[ACTION]` | `active` |
| Important result to read when convenient | `[UPDATE]` | `passive` |
| Important informational update that needs to be seen promptly | `[UPDATE]` | `active` |
| Requested test | `[TEST]` | `active` for a visible demo or `passive` for a quiet one |

Send routine progress to the chat. Use critical alerting only when immediate interruption is warranted by the impact of waiting. iOS must grant Bark Critical Alerts permission for sound through Silent mode. Leave repeating sound off unless requested. Use a normal or silent level for ordinary tests.

## Message format

- Write the title as `[PREFIX] Specific action or outcome`. Put the project or incident in the title or optional subtitle when it helps identify the work.
- Always write the message in Markdown in the language of the conversation. Apply Beautiful Prose. Load `$beautiful-prose` when installed. Lead with what changed or what needs attention, use concrete words and strong verbs, and keep it to a sentence or two when possible. Cut filler and repeated points.
- When Matheus needs to act or reply, name one concrete action or question and give the actual deadline and time zone when known. Ask him to respond in Codex. For an informational update, let the result stand on its own.
- End with the originating chat's link on its own line, such as `[Abrir no Codex](codex://threads/<thread-id>)`. Resolve the real chat before sending. See [Mobile links](references/mobile-links.md) for how to get and use the link.

## Send with Bark

- Call the configured Bark MCP tool `notify` with `group: "Codex"`, the chosen `level`, and the message in `markdown`. Set `url` to the same Codex chat link used on the last line so tapping the push opens that chat.
- Attach an image whenever it helps Matheus understand the update or decide what to do. Use Bark's `image` field for a relevant screenshot, chart, or other visual. Keep the action and key fact in the text. See [Bark fields](references/bark-fields.md) for choosing an attachment and using other optional fields.
- Look for Bark's send confirmation. A successful server reply verifies acceptance. Only report display or tap behavior when confirmed on the device. Check the result before resending to avoid duplicate pushes. If Bark is unavailable, surface the important action or status in chat.
