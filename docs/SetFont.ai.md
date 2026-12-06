+++
title = "SetFont"
api_version = "101051"
category = "General"
+++

# SetFont

Sets the font for a control or its child control.

## Signature

```lua
SetFont(*string* _fontStr_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| fontStr | string | The name of the font to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local control = Control.new()
control:SetFont("ZoFontGamepad42")
