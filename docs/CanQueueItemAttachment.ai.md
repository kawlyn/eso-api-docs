+++
title = "CanQueueItemAttachment"
api_version = "101051"
category = "General"
+++

# CanQueueItemAttachment

Checks if an item can be queued for attachment based on the provided bag, slot, and attachment slot indices.

## Signature

```lua
CanQueueItemAttachment(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *luaindex* _attachmentSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |
| attachmentSlot | luaindex | The attachment slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canAttach | bool | `true` if the item can be queued for attachment, otherwise `false`. |

## Example

```lua
local canAttach = CanQueueItemAttachment(bagId, slotIndex, attachedSlotIndex)
return canAttach
