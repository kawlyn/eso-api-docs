+++
title = "GetNumChampionDisciplineSkills"
api_version = "101051"
category = "General"
+++

# GetNumChampionDisciplineSkills

Returns the number of skills available in the specified champion discipline.

## Signature

```lua
GetNumChampionDisciplineSkills(luaindex disciplineIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineIndex | luaindex | The index of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSkills | integer | The number of skills in the specified champion discipline. |

## Example

```lua
local numSkills = GetNumChampionDisciplineSkills(disciplineIndex)
for skillIndex = 1, numSkills do
    -- Process each skill
end
