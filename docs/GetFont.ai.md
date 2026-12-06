+++
title = "GetFont"
api_version = "101051"
category = "General"
+++

# GetFont

Returns the font string constant for the chat system.

## Signature

```lua
GetFont()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| text | string | Returns a string constant representing the font (e.g., `ZoFontEditChat` or `ZoFontGamepadEditChat`). |

## Example

```lua
local font = self:GetFont()
