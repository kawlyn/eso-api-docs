+++
title = "SetWrapMode"
api_version = "101051"
category = "General"
+++

# SetWrapMode

Sets the text wrapping behavior for a control.

## Signature

```lua
SetWrapMode(*integer* _wrapMode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| wrapMode | integer | Sets the text wrapping behavior for the control. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local label = GetControl("MyControl", "Label")
label:SetWrapMode(TEXT_WRAP_MODE_ELLIPSIS)
