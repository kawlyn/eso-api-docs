+++
title = "GetSkillLineAnnouncementIconById"
api_version = "101051"
category = "General"
+++

# GetSkillLineAnnouncementIconById

Returns the texture name for the announcement icon of a specific skill line.

## Signature

```lua
GetSkillLineAnnouncementIconById(integer skillLineId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| announcementIcon | textureName | The texture name for the announcement icon. |

## Example

```lua
local icon = GetSkillLineAnnouncementIconById(skillLineId)
