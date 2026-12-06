+++
title = "GetGamepadVisualReferenceArt"
api_version = "101051"
category = "General"
+++

# GetGamepadVisualReferenceArt

Returns a string containing the texture path for the gamepad visual reference art.

## Signature

```lua
GetGamepadVisualReferenceArt()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| referenceArt | string | The texture path for the gamepad visual reference art. |

## Example

```lua
local texture = GetGamepadVisualReferenceArt()
control:SetTexture(texture)
