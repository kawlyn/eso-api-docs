+++
title = "IsMouseWithinClientArea"
api_version = "101051"
category = "General"
+++

# IsMouseWithinClientArea

Determines whether the mouse cursor is currently located within the client area of the game window.

## Signature

```lua
IsMouseWithinClientArea()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| insideClient | bool | True if the mouse is within the client area, otherwise false. |

## Example

```lua
local function IsSafeForSystemToCaptureMouseCursor()
    return IsMouseWithinClientArea() and not IsUserAdjustingClientWindow()
end
