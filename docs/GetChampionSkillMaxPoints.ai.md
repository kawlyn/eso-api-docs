+++
title = "GetChampionSkillMaxPoints"
api_version = "101051"
category = "General"
+++

# GetChampionSkillMaxPoints

Returns the maximum number of points a specific champion skill can have.

## Signature

```lua
GetChampionSkillMaxPoints(*integer* _championSkillId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The ID of the champion skill. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxPoints | integer | The maximum number of points the skill can have. |

## Example

```lua
local maxPoints = GetChampionSkillMaxPoints(championSkillId)
