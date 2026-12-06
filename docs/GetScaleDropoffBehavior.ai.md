+++
title = "GetScaleDropoffBehavior"
api_version = "101051"
category = "General"
+++

# GetScaleDropoffBehavior

Returns the scale dropoff behavior parameters for a specific map display pin type.

## Signature

```lua
GetScaleDropoffBehavior(*[MapDisplayPinType|#MapDisplayPinType]* _pinType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The type of map display pin. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| closeScale | number | The scale value when the pin is close. |
| farScale | number | The scale value when the pin is far. |
| closeScaleDistanceM | number | The distance in meters at which the close scale applies. |
| farScaleDistanceM | number | The distance in meters at which the far scale applies. |

## Example

No examples found in call sites.
