+++
title = "GetPerkIndexForSlotAtSlotIndex"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetPerkIndexForSlotAtSlotIndex

Retrieves the global perk index for a specific slot based on the slot flag and index.

## Signature

```lua
GetPerkIndexForSlotAtSlotIndex(*[VengeancePerkSlotFlags|#VengeancePerkSlotFlags]* _slotFlag_, *luaindex* _slotIndex_, *luaindex:nilable* _roleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotFlag | [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] | The slot flag to query. |
| slotIndex | luaindex | The slot index to query. |
| roleIndex | luaindex:nilable | The role index to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| globalPerkIndex | luaindex | The global perk index associated with the slot. |

## Example

```lua
local index = GetPerkIndexForSlotAtSlotIndex(slotFlag, slotIndex, roleIndex)
