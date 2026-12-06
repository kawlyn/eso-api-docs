+++
title = "GetDrawLayer"
api_version = "101051"
category = "General"
+++

# GetDrawLayer

Returns the draw layer of a control.

## Signature

```lua
GetDrawLayer()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| layer | DrawLayer | Returns the draw layer of the control. |

## Example

```lua
local drawLayer = self.control:GetDrawLayer()
