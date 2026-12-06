+++
title = "GetZoneStoryMilestoneReward"
api_version = "101051"
category = "General"
+++

# GetZoneStoryMilestoneReward

Returns the reward string associated with a specific zone story milestone ID.

## Signature

```lua
GetZoneStoryMilestoneReward(*integer* _milestoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| milestoneId | integer | The ID of the zone story milestone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| reward | string | The reward string associated with the milestone. |

## Example

```lua
local rewardText = GetZoneStoryMilestoneReward(milestoneId)
