+++
title = "GetBlendMode"
api_version = "101051"
category = "General"
+++

# GetBlendMode

Retrieves the blend mode of an effect object.

## Signature

```lua
GetBlendMode()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| blendMode | TextureBlendMode | The blend mode of the effect. |

## Example

```lua
local blendMode = effect:GetBlendMode()
