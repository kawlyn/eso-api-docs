+++
title = "GetChampionSkillType"
api_version = "101051"
category = "General"
+++

# GetChampionSkillType

Returns the type of a champion skill based on its ID.

## Signature

```lua
GetChampionSkillType(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillType | [ChampionSkillType|#ChampionSkillType] | The type of the champion skill. |

## Example

```lua
local skillType = GetChampionSkillType(championSkillId)
