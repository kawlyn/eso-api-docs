+++
title = "GetArtificialEffectTooltipText"
api_version = "101051"
category = "General"
+++

# GetArtificialEffectTooltipText

Returns the tooltip text for an artificial effect given its ID.

## Signature

```lua
GetArtificialEffectTooltipText(*integer* _artificialEffectId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| artificialEffectId | integer | The ID of the artificial effect. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tooltipText | string | The text to display in the tooltip. |

## Example

```lua
local text = GetArtificialEffectTooltipText(12345)
