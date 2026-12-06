+++
title = "GetNumGoalsAchievedForAntiquity"
api_version = "101051"
category = "General"
+++

# GetNumGoalsAchievedForAntiquity

Returns the number of goals achieved for a specific antiquity.

## Signature

```lua
GetNumGoalsAchievedForAntiquity(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAchievedGoals | integer | The number of goals achieved for the antiquity. |

## Example

```lua
local numAchieved = GetNumGoalsAchievedForAntiquity(antiquityId)
