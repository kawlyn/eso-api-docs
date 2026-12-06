+++
title = "GetZoneStoryMilestoneNumCriteria"
api_version = "101051"
category = "General"
+++

# GetZoneStoryMilestoneNumCriteria

Returns the total number of criteria for a specific zone story milestone.

## Signature

```lua
GetZoneStoryMilestoneNumCriteria(*integer* _milestoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| milestoneId | integer | The ID of the zone story milestone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCriteria | integer | The total number of criteria for the milestone. |

## Example

```lua
local numTotalCriteria = GetZoneStoryMilestoneNumCriteria(milestoneId)
