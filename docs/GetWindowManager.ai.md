+++
title = "GetWindowManager"
api_version = "101051"
category = "General"
+++

# GetWindowManager

Retrieves the global window manager object used to create and manage UI controls.

## Signature

```lua
GetWindowManager()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| windowManager | object | Retrieves the global window manager object used to create and manage UI controls. |

## Example

```lua
local windowManager = GetWindowManager()
local debugTexture = windowManager:CreateControl("DebugTexture", parentControl, CT_TEXTURE)
