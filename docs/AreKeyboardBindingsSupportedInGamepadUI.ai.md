+++
title = "AreKeyboardBindingsSupportedInGamepadUI"
api_version = "101051"
category = "General"
+++

# AreKeyboardBindingsSupportedInGamepadUI

Returns whether keyboard bindings are supported in the gamepad UI.

## Signature

```lua
AreKeyboardBindingsSupportedInGamepadUI()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None |  |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keyboardBindingsSupported | bool | True if keyboard bindings are supported in the gamepad UI, false otherwise. |

## Example

```lua
local supported = AreKeyboardBindingsSupportedInGamepadUI()
