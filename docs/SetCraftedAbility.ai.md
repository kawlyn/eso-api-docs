+++
title = "SetCraftedAbility"
api_version = "101051"
category = "General"
+++

# SetCraftedAbility

Sets the crafted ability information and script IDs on a tooltip control.

## Signature

```lua
SetCraftedAbility(craftedAbilityId, primaryScriptId, secondaryScriptId, tertiaryScriptId, displayFlags)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| primaryScriptId | integer | The ID of the primary script. |
| secondaryScriptId | integer | The ID of the secondary script. |
| tertiaryScriptId | integer | The ID of the tertiary script. |
| displayFlags | [ScribingTooltipDisplayFlags|#ScribingTooltipDisplayFlags] | Flags determining how the tooltip displays the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local primaryScriptId = 12345
local secondaryScriptId = 67890
local tertiaryScriptId = 11111
local displayFlags = SCRIBING_TOOLTIP_DISPLAY_FLAGS_SHOW_SELECTED_SCRIPTS
AbilityTooltip:SetCraftedAbility(50000, primaryScriptId, secondaryScriptId, tertiaryScriptId, displayFlags)
