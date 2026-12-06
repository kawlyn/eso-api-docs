+++
title = "SetMultiLine"
api_version = "101051"
category = "General"
+++

# SetMultiLine

Enables multi-line text input for an edit control.

## Signature

```lua
SetMultiLine(*bool* _isMultiLine_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| isMultiLine | bool | Sets whether the edit control accepts multiple lines of text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local editControl = GetEditControl()
editControl:SetMultiLine(true)
