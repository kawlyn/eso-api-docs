+++
title = "GetChampionAbilityId"
api_version = "101051"
category = "General"
+++

# GetChampionAbilityId

Returns the ability ID associated with a given champion skill ID.

## Signature

```lua
GetChampionAbilityId(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID associated with the champion skill. |

## Example

```lua
local abilityId = GetChampionAbilityId(championSkillId)
