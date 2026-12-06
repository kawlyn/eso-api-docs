+++
title = "SetVerticalCooldownLeadingEdgeHeight"
api_version = "101051"
category = "General"
+++

# SetVerticalCooldownLeadingEdgeHeight

Sets the height of the leading edge for vertical cooldowns on a control.

## Signature

```lua
SetVerticalCooldownLeadingEdgeHeight(*integer* _leadingEdgeHeight_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| leadingEdgeHeight | integer | The height of the leading edge. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
control.cooldown:SetVerticalCooldownLeadingEdgeHeight(12)
