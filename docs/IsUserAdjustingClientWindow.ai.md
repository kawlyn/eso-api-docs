+++
title = "IsUserAdjustingClientWindow"
api_version = "101051"
category = "General"
+++

# IsUserAdjustingClientWindow

Returns true if the user is currently resizing or moving the client window.

## Signature

```lua
IsUserAdjustingClientWindow()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | No parameters |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAdjusting | bool | Returns true if the user is resizing or moving the client window. |

## Example

```lua
local isAdjusting = IsUserAdjustingClientWindow()
