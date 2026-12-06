+++
title = "GetUICustomScale"
api_version = "101051"
category = "General"
+++

# GetUICustomScale

Returns the current custom UI scale factor applied to the interface.

## Signature

```lua
GetUICustomScale()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| scale | number | The current custom UI scale factor. |

## Example

```lua
local customScale = GetUICustomScale()
local size = 100 / customScale
