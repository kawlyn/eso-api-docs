+++
title = "IsGamepadUISupported"
api_version = "101051"
category = "General"
+++

# IsGamepadUISupported

Determines whether the gamepad user interface is currently supported by the client.

## Signature

```lua
IsGamepadUISupported()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGamepadUISupported | bool | `true` if gamepad UI is supported, otherwise `false`. |

## Example

```lua
if not IsGamepadUISupported() then
    return
end
