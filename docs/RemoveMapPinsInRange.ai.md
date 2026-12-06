+++
title = "RemoveMapPinsInRange"
api_version = "101051"
category = "General"
+++

# RemoveMapPinsInRange

Removes map pins within a specific range of pin types.

## Signature

```lua
RemoveMapPinsInRange(*[MapDisplayPinType|#MapDisplayPinType]* _startType_, *[MapDisplayPinType|#MapDisplayPinType]* _endType_, *integer:nilable* _param1_, *integer:nilable* _param2_, *integer:nilable* _param3_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| startType | MapDisplayPinType | None |
| endType | MapDisplayPinType | None |
| param1 | integer:nilable | None |
| param2 | integer:nilable | None |
| param3 | integer:nilable | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RemoveMapPinsInRange(MAP_PIN_TYPE_TRI_BATTLE_SMALL, MAP_PIN_TYPE_EBONHEART_VS_DAGGERFALL_LARGE)
