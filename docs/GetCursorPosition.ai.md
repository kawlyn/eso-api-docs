+++
title = "GetCursorPosition"
api_version = "101051"
category = "General"
+++

# GetCursorPosition

Gets the current X and Y coordinates of the cursor.

## Signature

```lua
GetCursorPosition(*integer* _cursorId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorId | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| x | number | None |
| y | number | None |

## Example

```lua
local oldPos = editControl:GetCursorPosition()
editControl:SetText(CorrectCharacterNameCase(nameText))
editControl:SetCursorPosition(oldPos)
