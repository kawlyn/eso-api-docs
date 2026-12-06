+++
title = "SetSubclassingSkillLineById"
api_version = "101051"
category = "General"
+++

# SetSubclassingSkillLineById

Sets the skill line data for a tooltip when subclassing is active.

## Signature

```lua
SetSubclassingSkillLineById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | The ID of the skill line to display in the tooltip. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SkillTooltip:SetSubclassingSkillLineById(skillLineId)
