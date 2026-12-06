+++
title = "IsControlKeyDown"
api_version = "101051"
category = "General"
+++

# IsControlKeyDown

Checks whether the Control key is currently pressed down.

## Signature

```lua
IsControlKeyDown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCtrlDown | bool | Indicates whether the Control key is currently pressed down. |

## Example

```lua
if IsControlKeyDown() then
    print("Control key is pressed")
end
