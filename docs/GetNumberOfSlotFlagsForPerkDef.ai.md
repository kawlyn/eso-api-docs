+++
title = "GetNumberOfSlotFlagsForPerkDef"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumberOfSlotFlagsForPerkDef

Returns the number of slot flags associated with the specified perk definition at the given rank and unlock index.

## Signature

```lua
GetNumberOfSlotFlagsForPerkDef(luaindex rank, luaindex unlockIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The rank of the perk. |
| unlockIndex | luaindex | The index of the perk reward. |
| roleIndex | luaindex:nilable | The index of the role. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSlotFlags | integer | The number of slot flags for the perk definition. |

## Example

```lua
local numSlotFlags = GetNumberOfSlotFlagsForPerkDef(self.rankData:GetIndex(), self.perkRewardIndex)
