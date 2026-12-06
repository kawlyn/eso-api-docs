+++
title = "SetScaleDropoffBehavior"
api_version = "101051"
category = "General"
+++

# SetScaleDropoffBehavior

Sets the scaling behavior for a map pin type based on the distance from the player.

## Signature

```lua
SetScaleDropoffBehavior(*[MapDisplayPinType|#MapDisplayPinType]* _pinType_, *number* _closeScale_, *number* _farScale_, *number* _closeScaleDistanceM_, *number* _farScaleDistanceM_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | [MapDisplayPinType|#MapDisplayPinType] | The type of map pin to configure. |
| closeScale | number | The scale of the pin when close to the player. |
| farScale | number | The scale of the pin when far from the player. |
| closeScaleDistanceM | number | The distance in meters at which the pin reaches the close scale. |
| farScaleDistanceM | number | The distance in meters at which the pin reaches the far scale. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
