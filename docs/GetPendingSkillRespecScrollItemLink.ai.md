+++
title = "GetPendingSkillRespecScrollItemLink"
api_version = "101051"
category = "General"
+++

# GetPendingSkillRespecScrollItemLink

Returns the item link for the pending skill respec scroll.

## Signature

```lua
GetPendingSkillRespecScrollItemLink()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | Returns the item link for the pending skill respec scroll. |

## Example

```lua
local scrollItemLink = GetPendingSkillRespecScrollItemLink()
local scrollName = GetItemLinkName(scrollItemLink)
local scrollDisplayQuality = GetItemLinkDisplayQuality(scrollItemLink)
local qualityColor = GetItemQualityColor(scrollDisplayQuality)
local costText = zo_strformat(SI_SKILL_RESPEC_CONFIRM_DIALOG_BODY_COST_SCROLL, qualityColor:Colorize(scrollName))
