+++
title = "GetCompanionSkillLineDynamicInfo"
api_version = "101051"
category = "General"
+++

# GetCompanionSkillLineDynamicInfo

Retrieves the current rank, active status, and discovered status for a specific companion skill line.

## Signature

```lua
GetCompanionSkillLineDynamicInfo(skillLineId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the companion skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | luaindex | The current rank of the skill line. |
| active | bool | Whether the skill line is currently active. |
| discovered | bool | Whether the skill line has been discovered. |

## Example

```lua
local rank, isActive, isDiscovered = GetCompanionSkillLineDynamicInfo(skillLineId)
