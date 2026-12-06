+++
title = "TransferFromGuildBank"
api_version = "101051"
category = "Guilds"
+++

# TransferFromGuildBank

Transfers an item from the guild bank to the cursor.

## Signature

```lua
TransferFromGuildBank(*integer* _slotId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotId | integer | The slot index of the item in the guild bank. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local sourceSlotIndex = 1
TransferFromGuildBank(sourceSlotIndex)
