+++
title = "UpdateCursorPosition"
api_version = "101051"
category = "General"
+++

# UpdateCursorPosition

Moves a virtual cursor to a specified position.

## Signature

```lua
UpdateCursorPosition(*integer* _cursorId_, *layout_measurement* _x_, *layout_measurement* _y_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorId | integer | The identifier of the cursor to move. |
| x | layout_measurement | The horizontal position for the cursor. |
| y | layout_measurement | The vertical position for the cursor. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
WINDOW_MANAGER:UpdateCursorPosition(self.cursorId, self.x, self.y)
