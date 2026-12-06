+++
title = "GetChampionSkillId"
api_version = "101051"
category = "General"
+++

# GetChampionSkillId

Returns the unique ID of a champion skill based on the discipline index and the skill index within that discipline.

## Signature

```lua
GetChampionSkillId(disciplineIndex, championSkillIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineIndex | luaindex | Index of the champion discipline. |
| championSkillIndex | luaindex | Index of the skill within the discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The unique ID of the champion skill. |

## Example

```lua
local skillId = GetChampionSkillId(disciplineIndex, skillIndex)
