+++
title = "GetZoneStoryMilestoneInfo"
api_version = "101051"
category = "General"
+++

# GetZoneStoryMilestoneInfo

Retrieves information about a zone story milestone, including its name, icon, lock status, and locked description.

## Signature

```lua
GetZoneStoryMilestoneInfo(*integer* _milestoneId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| milestoneId | integer | The ID of the zone story milestone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the zone story milestone. |
| icon | textureName | The texture name for the milestone icon. |
| isLocked | bool | Whether the milestone is locked. |
| lockedDescription | string | The description text for the locked milestone. |

## Example

```lua
local name, icon, isLocked, lockedText = GetZoneStoryMilestoneInfo(milestoneId)
