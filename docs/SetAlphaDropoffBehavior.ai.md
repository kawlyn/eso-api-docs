+++
title = "SetAlphaDropoffBehavior"
api_version = "101051"
category = "General"
+++

# SetAlphaDropoffBehavior

Sets the alpha dropoff behavior for a specific map display pin type based on distance.

## Signature

```lua
SetAlphaDropoffBehavior(*[MapDisplayPinType|#MapDisplayPinType]* _pinType_, *number* _closeAlpha_, *number* _farAlpha_, *number* _closeAlphaDistanceM_, *number* _farAlphaDistanceM_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The type of map pin to affect. |
| closeAlpha | number | The alpha value at the close distance. |
| farAlpha | number | The alpha value at the far distance. |
| closeAlphaDistanceM | number | The distance in meters where the pin reaches the close alpha. |
| farAlphaDistanceM | number | The distance in meters where the pin reaches the far alpha. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
