+++
title = "GetZoneStoryMilestoneCriterionByIndex"
api_version = "101051"
category = "General"
+++

# GetZoneStoryMilestoneCriterionByIndex

Retrieves the description and completion status of a specific criterion for a zone story milestone.

## Signature

```lua
GetZoneStoryMilestoneCriterionByIndex(*integer* _milestoneId_, *luaindex* _criterionIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| milestoneId | integer | The ID of the zone story milestone. |
| criterionIndex | luaindex | The index of the criterion to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| criterionDescription | string | The description of the criterion. |
| criterionCompleted | bool | True if the criterion is completed, false otherwise. |

## Example

```lua
local milestoneId = 12345
local criterionIndex = 1
local description, isCompleted = GetZoneStoryMilestoneCriterionByIndex(milestoneId, criterionIndex)
if isCompleted then
    d(description)
end
