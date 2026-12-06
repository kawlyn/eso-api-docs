+++
title = "SetLinesInheritAlpha"
api_version = "101051"
category = "General"
+++

# SetLinesInheritAlpha

Sets whether lines inherit alpha transparency.

## Signature

```lua
SetLinesInheritAlpha(bool linesInheritAlpha)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| linesInheritAlpha | bool | Controls whether lines inherit alpha transparency. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local buffer = GetControl("MyWindow", "Buffer")
buffer:SetLinesInheritAlpha(true)
