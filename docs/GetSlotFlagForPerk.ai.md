+++
title = "GetSlotFlagForPerk"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotFlagForPerk

Retrieves the flag for a specific slot associated with a perk at a given rank and unlock index.

## Signature

```lua
GetSlotFlagForPerk(luaindex rank, luaindex unlockIndex, luaindex slotIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The rank of the perk. |
| unlockIndex | luaindex | The index of the perk unlock. |
| slotIndex | luaindex | The index of the slot. |
| roleIndex | luaindex:nilable | The index of the role. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slotFlag | VengeancePerkSlotFlags | The flag for the slot. |

## Example

```lua
local slotFlag = GetSlotFlagForPerk(rank, unlockIndex, slotIndex, roleIndex)
