+++
title = "SetTopLineIndex"
api_version = "101051"
category = "General"
+++

# SetTopLineIndex

Sets the vertical scroll position of a text control to the specified line index.

## Signature

```lua
SetTopLineIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | Sets the vertical scroll position of the text control to the specified line index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local textControl = GetControl("MyControl", "TextEdit")
textControl:SetTopLineIndex(1)
