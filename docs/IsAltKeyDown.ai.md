+++
title = "IsAltKeyDown"
api_version = "101051"
category = "General"
+++

# IsAltKeyDown

Checks whether the Alt key is currently pressed down.

## Signature

```lua
IsAltKeyDown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAltDown | bool | Returns true if the Alt key is pressed, false otherwise. |

## Example

```lua
if IsAltKeyDown() then
    print("Alt key is pressed")
end
