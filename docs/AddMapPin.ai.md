+++
title = "AddMapPin"
api_version = "101051"
category = "General"
+++

# AddMapPin

Adds a map pin to the map display.

## Signature

```lua
AddMapPin(*[MapDisplayPinType|#MapDisplayPinType]* _pinType_, *integer* _param1_, *integer* _param2_, *integer* _param3_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The type of map pin to add. |
| param1 | integer | The first integer parameter. |
| param2 | integer | The second integer parameter. |
| param3 | integer | The third integer parameter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local pinType = MAP_PIN_TYPE_KEEP
local keepId = 12345
AddMapPin(pinType, keepId)
