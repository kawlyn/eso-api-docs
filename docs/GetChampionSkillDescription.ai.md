+++
title = "GetChampionSkillDescription"
api_version = "101051"
category = "General"
+++

# GetChampionSkillDescription

Returns the description string for a champion skill based on the number of pending points.

## Signature

```lua
GetChampionSkillDescription(*integer* _championSkillId_, *integer* _numPendingPoints_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| championSkillId | integer | The unique identifier of the champion skill. |
| numPendingPoints | integer | The number of pending points to calculate the description. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description string for the skill. |

## Example

```lua
local skillId = 12345
local points = 1
local description = GetChampionSkillDescription(skillId, points)
print(description)
