+++
title = "GetCenterOveredPinInfo"
api_version = "101051"
category = "General"
+++

# GetCenterOveredPinInfo

Returns information about the map pin currently centered on the map display.

## Signature

```lua
GetCenterOveredPinInfo(luaindex centerOveredPinIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| centerOveredPinIndex | luaindex | The index of the map pin to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description of the pin. |
| type | MapDisplayPinType | The type of the pin. |
| distanceFromPlayerCM | number | The distance from the player in centimeters. |
| drawLayer | DrawLayer | The draw layer of the pin. |
| drawLevel | integer | The draw level of the pin. |
| suppressed | bool | Whether the pin is suppressed. |

## Example

No examples found in call sites.
