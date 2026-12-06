+++
title = "SetCursorPosition"
api_version = "101051"
category = "General"
+++

# SetCursorPosition

Moves the text cursor to a specific index in an edit control.

## Signature

```lua
SetCursorPosition(*integer* _cursorPosition_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorPosition | integer | The index to move the cursor to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
editControl:SetCursorPosition(0)
