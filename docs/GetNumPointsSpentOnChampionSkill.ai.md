+++
title = "GetNumPointsSpentOnChampionSkill"
api_version = "101051"
category = "General"
+++

# GetNumPointsSpentOnChampionSkill

Returns the number of points spent on a specific champion skill.

## Signature

```lua
GetNumPointsSpentOnChampionSkill(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The unique ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSpentPoints | integer | The number of points currently spent on the specified champion skill. |

## Example

```lua
local points = GetNumPointsSpentOnChampionSkill(championSkillId)
print("Points spent: " .. points)
