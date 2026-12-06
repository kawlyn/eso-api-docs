+++
title = "GetNumberOfPerksAvailableToLoadoutRoleDefInSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumberOfPerksAvailableToLoadoutRoleDefInSlot

Returns the number of perks available for a specific vengeance perk slot and role index.

## Signature

```lua
GetNumberOfPerksAvailableToLoadoutRoleDefInSlot([VengeancePerkSlotFlags|#VengeancePerkSlotFlags] aSlotFlag, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aSlotFlag | [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] | The vengeance perk slot flag. |
| roleIndex | luaindex:nilable | The role index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPerks | integer | The number of perks available. |

## Example

```lua
local numSlotPerks = GetNumberOfPerksAvailableToLoadoutRoleDefInSlot(VengeancePerkSlotFlags.Slot1, 1)
