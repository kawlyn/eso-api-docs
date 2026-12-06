+++
title = "SetBarAlignment"
api_version = "101051"
category = "General"
+++

# SetBarAlignment

Sets the alignment of a bar control to a specified value.

## Signature

```lua
SetBarAlignment(*[BarAlignment|#BarAlignment]* _barAlignment_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| barAlignment | [BarAlignment|#BarAlignment] | The alignment setting to apply to the bar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
leftBar:SetBarAlignment(BAR_ALIGNMENT_REVERSE)
