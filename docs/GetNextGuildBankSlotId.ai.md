+++
title = "GetNextGuildBankSlotId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNextGuildBankSlotId

Returns the next slot ID in the guild bank inventory.

## Signature

```lua
GetNextGuildBankSlotId(*integer:nilable* _lastSlotId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastSlotId | integer:nilable | The slot ID to find the next slot after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextSlotId | integer:nilable | The next slot ID in the guild bank. |

## Example

```lua
local nextSlot = GetNextGuildBankSlotId(currentSlot)
