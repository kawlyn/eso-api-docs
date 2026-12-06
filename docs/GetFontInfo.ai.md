+++
title = "GetFontInfo"
api_version = "101051"
category = "General"
+++

# GetFontInfo

Retrieves the font face, size, and option from a control.

## Signature

```lua
GetFontInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| face | string | The font face name. |
| size | integer | The font size. |
| option | string | The font option. |

## Example

```lua
local face, size, option = control:GetFontInfo()
