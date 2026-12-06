+++
title = "SetSkillLineById"
api_version = "101051"
category = "General"
+++

# SetSkillLineById

Sets the skill line data for a tooltip control.

## Signature

```lua
SetSkillLineById(*integer* _skillLineId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineId | integer | Identifies the skill line to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SkillTooltip:SetSkillLineById(control.skillLineData:GetId())
