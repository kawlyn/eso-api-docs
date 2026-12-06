+++
title = "GetTotalNumGoalsForAntiquity"
api_version = "101051"
category = "General"
+++

# GetTotalNumGoalsForAntiquity

Returns the total number of goals associated with a specific antiquity.

## Signature

```lua
GetTotalNumGoalsForAntiquity(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGoals | integer | The total number of goals for the antiquity. |

## Example

```lua
local totalGoals = GetTotalNumGoalsForAntiquity(antiquityId)
