+++
title = "IsCapsLockOn"
api_version = "101051"
category = "General"
+++

# IsCapsLockOn

Returns a boolean indicating whether the Caps Lock key is currently enabled.

## Signature

```lua
IsCapsLockOn()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCapsLockOn | bool | Indicates whether the Caps Lock key is currently enabled. |

## Example

```lua
local isCapsLockOn = IsCapsLockOn()
self.capsLockWarning:SetHidden(not isCapsLockOn)
