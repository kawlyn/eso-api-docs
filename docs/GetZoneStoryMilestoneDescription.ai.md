+++
title = "GetZoneStoryMilestoneDescription"
api_version = "101051"
category = "General"
+++

# GetZoneStoryMilestoneDescription

Returns the description text for a specific zone story milestone ID.

## Signature

```lua
GetZoneStoryMilestoneDescription(*integer* _milestoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| milestoneId | integer | The ID of the zone story milestone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the zone story milestone. |

## Example

```lua
local milestoneId = 12345
bodySection:AddLine(GetZoneStoryMilestoneDescription(milestoneId), self:GetStyle("flavorText"))
