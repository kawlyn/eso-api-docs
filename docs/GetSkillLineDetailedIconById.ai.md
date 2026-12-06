+++
title = "GetSkillLineDetailedIconById"
api_version = "101051"
category = "General"
+++

# GetSkillLineDetailedIconById

Retrieves the detailed icon texture for a specific skill line.

## Signature

```lua
GetSkillLineDetailedIconById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| detailedIcon | textureName | The texture path for the detailed icon. |

## Example

```lua
local icon = GetSkillLineDetailedIconById(skillLineId)
