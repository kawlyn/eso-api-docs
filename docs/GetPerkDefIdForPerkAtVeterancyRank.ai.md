+++
title = "GetPerkDefIdForPerkAtVeterancyRank"
api_version = "101051"
category = "General"
+++

# GetPerkDefIdForPerkAtVeterancyRank

Returns the perk definition ID for a specific perk at a given veteran rank.

## Signature

```lua
GetPerkDefIdForPerkAtVeterancyRank(luaindex rank, luaindex unlockIndex, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The veteran rank index. |
| unlockIndex | luaindex | The perk unlock index. |
| roleIndex | luaindex:nilable | The role index, if applicable. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| perkDefId | integer | The perk definition ID. |

## Example

```lua
local perkId = GetPerkDefIdForPerkAtVeterancyRank(rank, unlockIndex)
