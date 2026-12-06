+++
title = "GetArmoryBuildChampionSpentPointsByDiscipline"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildChampionSpentPointsByDiscipline

Returns the number of champion points spent in a specific discipline for a given armory build index.

## Signature

```lua
GetArmoryBuildChampionSpentPointsByDiscipline(*luaindex* _buildIndex_, *integer* _disciplineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |
| disciplineId | integer | The ID of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| spentPoints | integer | The number of champion points spent in the specified discipline. |

## Example

```lua
function ZO_ArmoryBuildData:GetChampionSpentPointsByDiscipline(disciplineId)
    return GetArmoryBuildChampionSpentPointsByDiscipline(self.buildIndex, disciplineId)
end
