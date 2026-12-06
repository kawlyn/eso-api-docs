+++
title = "SetAutoRectClipChildren"
api_version = "101051"
category = "General"
+++

# SetAutoRectClipChildren

Enables or disables automatic clipping of child controls to the control's rectangle.

## Signature

```lua
SetAutoRectClipChildren(*bool* _autoRectClipChildren_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| autoRectClipChildren | bool | A boolean value indicating whether to enable automatic rectangle clipping for child controls. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function FactorySetup(segment)
    segment:SetAutoRectClipChildren(true)
end
