+++
title = "GetCompanionSkillLineNameById"
api_version = "101051"
category = "General"
+++

# GetCompanionSkillLineNameById

Returns the localized name of a companion skill line given its ID.

## Signature

```lua
GetCompanionSkillLineNameById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the companion skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the companion skill line. |

## Example

```lua
local skillLineId = 1
local skillName = GetCompanionSkillLineNameById(skillLineId)
