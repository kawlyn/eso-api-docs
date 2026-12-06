+++
title = "GetIndexOfPerkInSlotForRole"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetIndexOfPerkInSlotForRole

Retrieves the global index of a perk based on a slot flag and a role index.

## Signature

```lua
GetIndexOfPerkInSlotForRole(*[VengeancePerkSlotFlags|#VengeancePerkSlotFlags]* _slotFlag_, *luaindex:nilable* _roleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotFlag | VengeancePerkSlotFlags | The slot flag identifying the specific slot. |
| roleIndex | luaindex:nilable | The role index to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| globalPerkIndex | luaindex | The global index of the perk in the slot. |

## Example

```lua
local perkGlobalIndex = GetIndexOfPerkInSlotForRole(slot, self.index)
