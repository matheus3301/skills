# Bark notify fields

The device-specific Bark MCP supplies the recipient. The tool arguments can contain the following fields.

| Field | Type and use |
| --- | --- |
| `title`, `subtitle` | Strings. Use the prefix in the title and use the subtitle for distinct context. |
| `markdown` | String. Use this for every push. Bark supports bold, links, inline code, and short lists. Use standard JSON newlines and put the main point first for compact previews. Bark gives this field precedence over `body`. |
| `group` | String. Use `Codex` for this workflow. |
| `url` | String. Use the same live Codex chat link as the final line of the Markdown body. See [Mobile links](mobile-links.md). |
| `image` | Direct HTTPS image URL reachable from the phone. Attach a relevant screenshot, chart, or other visual whenever it helps explain the update or the decision. Expand the push to see it. Markdown image syntax can appear as link text. |
| `icon` | Direct HTTPS image URL for the small notification icon. Use only if it helps identify the source. Bark caches media by URL, so use a new URL when the image changes. |
| `copy` | String copied when Matheus uses Bark's copy action. Useful for an exact chat title or ticket ID. |
| `isArchive`, `ttl` | Use the string `"1"` to archive or `"0"` to skip archiving. Omit to use Bark's app setting. Numeric `ttl` is the number of seconds an archived notification lives in history. Set it for content that expires. |
| `level` | One of `passive`, `active`, `timeSensitive`, or `critical`. Focus and delivery behavior depend on the iPhone settings. |
| `sound` | Optional Bark ringtone name such as `minuet`. Omit to use the user's settings. |
| `volume`, `call` | `volume` is a number from 0 to 10 for critical alerts. The string `call: "1"` repeats the ringtone for up to 30 seconds. Use these only when the request calls for them. |
| `badge` | Number that sets the Bark app badge. Zero can also clear Bark notifications from Notification Center. Only set when requested. |

Bark's REST API exposes additional fields. Use the live MCP tool schema when adding fields to a push.

## Choose an image

Use the clearest visual already available, such as a cropped error screenshot, a chart showing the change, or a before-and-after comparison. The image URL must return the image itself and be reachable by Bark on the iPhone. Use an existing access-appropriate location. Keep private images without a suitable URL in the linked Codex chat, and keep urgent alerts moving with the essential finding and action in the text.

## Example

Replace the example chat ID and image URL with the live chat ID and the actual chart.

```json
{
  "title": "[URGENT] Approve checkout rollback",
  "markdown": "Checkout errors rose to 12% after the deploy. Reply `rollback` in Codex by **16:00 BRT** to restore the previous release.\n\n[Open in Codex](codex://threads/01234567-89ab-4cde-8f01-23456789abcd)",
  "url": "codex://threads/01234567-89ab-4cde-8f01-23456789abcd",
  "image": "https://example.com/checkout-errors.png",
  "group": "Codex",
  "level": "timeSensitive",
  "isArchive": "1"
}
```

- [Bark MCP tool schema](https://github.com/Finb/bark-server/blob/master/route_mcp.go)
- [Bark notification parameters](https://github.com/Finb/Bark/blob/master/docs/en-us/params.md)
