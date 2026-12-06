+++
title = "GetAlphaDropoffBehavior"
api_version = "101051"
category = "General"
+++

# GetAlphaDropoffBehavior

Returns the alpha dropoff behavior values for a specific map display pin type.

## Signature

```lua
GetAlphaDropoffBehavior(*[MapDisplayPinType|#MapDisplayPinType]* _pinType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The type of map display pin to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| closeAlpha | number | The alpha value when the pin is at the close distance. |
| farAlpha | number | The alpha value when the pin is at the far distance. |
| closeAlphaDistanceM | number | The distance in meters at which the close alpha applies. |
| farAlphaDistanceM | number | The distance in meters at which the far alpha applies. |

## Example

No examples found in call sites.
