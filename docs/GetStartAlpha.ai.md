+++
title = "GetStartAlpha"
api_version = "101051"
category = "General"
+++

# GetStartAlpha

Returns the starting alpha value for the death recap icon.

## Signature

```lua
GetStartAlpha()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startAlpha | number | The starting alpha value for the death recap icon. |

## Example

```lua
local startAlpha = self:GetStartAlpha()
self.killingBlowIcon:SetAlpha(startAlpha)
