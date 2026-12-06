+++
title = "GetChampionSkillName"
api_version = "101051"
category = "General"
+++

# GetChampionSkillName

Returns the localized name of a champion skill based on the provided skill ID.

## Signature

```lua
GetChampionSkillName(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillName | string | The localized name of the champion skill. |

## Example

```lua
local skillName = GetChampionSkillName(championSkillId)
print(skillName)
