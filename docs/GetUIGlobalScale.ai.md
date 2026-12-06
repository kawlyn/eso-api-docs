+++
title = "GetUIGlobalScale"
api_version = "101051"
category = "General"
+++

# GetUIGlobalScale

Retrieves the current global scale factor used to convert between UI coordinate units and screen space pixels.

## Signature

```lua
GetUIGlobalScale()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| scale | number | The current global scale factor. |

## Example

```lua
local scale = GetUIGlobalScale()
local screenSpaceX = uiX * scale
