+++
title = "GetMailQueuedAttachmentLink"
api_version = "101051"
category = "General"
+++

# GetMailQueuedAttachmentLink

Returns a link string for a specific attachment slot in the mail queue, formatted according to the specified link style.

## Signature

```lua
GetMailQueuedAttachmentLink(luaindex attachmentSlot, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| attachmentSlot | luaindex | The slot index of the attachment in the mail queue. |
| linkStyle | [LinkStyle|#LinkStyle] | The style to use for the link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The link string for the attachment. |

## Example

No examples found in call sites.
