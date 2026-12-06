+++
title = "GetSkillLineNameById"
api_version = "101051"
category = "General"
+++

# GetSkillLineNameById

Returns the localized name of a skill line given its ID.

## Signature

```lua
GetSkillLineNameById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the skill line. |

## Example

```lua
local skillLineId = 12345
local skillLineName = GetSkillLineNameById(skillLineId)
print(skillLineName)
