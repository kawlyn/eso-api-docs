+++
title = "GetEmperorAllianceBonusAbilityId"
api_version = "101051"
category = "General"
+++

# GetEmperorAllianceBonusAbilityId

Returns the ability ID for the Emperor alliance bonus at a specific rank.

## Signature

```lua
GetEmperorAllianceBonusAbilityId(rankIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rankIndex | integer | The rank index of the Emperor bonus. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID. |

## Example

```lua
local abilityId = GetEmperorAllianceBonusAbilityId(emperorBonusRank)
