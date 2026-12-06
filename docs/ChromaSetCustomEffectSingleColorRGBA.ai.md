+++
title = "ChromaSetCustomEffectSingleColorRGBA"
api_version = "101051"
category = "General"
+++

# ChromaSetCustomEffectSingleColorRGBA

Sets the color of a custom effect using RGBA values.

## Signature

```lua
ChromaSetCustomEffectSingleColorRGBA(integer effectId, number red, number green, number blue, number alpha)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| effectId | integer | The ID of the effect to modify. |
| red | number | The red component of the color (0 to 1). |
| green | number | The green component of the color (0 to 1). |
| blue | number | The blue component of the color (0 to 1). |
| alpha | number | The alpha component of the color (0 to 1). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ChromaSetCustomEffectSingleColorRGBA(1, 1.0, 0.0, 0.0, 1.0)  -- Sets effect with ID 1 to fully opaque red
