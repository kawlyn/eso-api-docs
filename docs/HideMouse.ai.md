+++
title = "HideMouse"
api_version = "101051"
category = "General"
+++

# HideMouse

Hides the mouse cursor. If `onlyConsiderWhileMoving` is true, the cursor is hidden only when the player is moving; otherwise, it is hidden regardless of movement.

## Signature

```lua
HideMouse(bool onlyConsiderWhileMoving)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| onlyConsiderWhileMoving | bool | If true, hides the mouse only when the player is moving. If false, hides the mouse regardless of movement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
HideMouse(ONLY_CONSIDER_MOUSE_VISIBILITY_WHILE_MOVING)
