+++
title = "CreateCursor"
api_version = "101051"
category = "General"
+++

# CreateCursor

Creates a cursor object at the specified screen coordinates.

## Signature

```lua
CreateCursor(layout_measurement x, layout_measurement y)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| x | layout_measurement | The X coordinate. |
| y | layout_measurement | The Y coordinate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cursorId | integer | The unique identifier for the created cursor. |

## Example

```lua
local cursorId = WINDOW_MANAGER:CreateCursor(100, 200)
