+++
title = "RemoveQueuedItemAttachment"
api_version = "101051"
category = "General"
+++

# RemoveQueuedItemAttachment

Removes a queued item attachment from the specified slot index.

## Signature

```lua
*RemoveQueuedItemAttachment(*luaindex* _attachmentSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| attachmentSlot | luaindex | The index of the attachment slot to remove. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RemoveQueuedItemAttachment(index)
