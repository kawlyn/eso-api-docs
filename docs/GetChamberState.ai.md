+++
title = "GetChamberState"
api_version = "101051"
category = "General"
+++

# GetChamberState

Returns the current state and progress of a lockpick chamber.

## Signature

```lua
GetChamberState(*luaindex* _chamberIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chamberIndex | luaindex | The index of the lockpick chamber. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chamberState | integer | The current state of the chamber. |
| chamberProgress | number | The progress value of the chamber. |

## Example

```lua
local chamberState, chamberProgress = GetChamberState(chamberIndex)
spring.totalProgress = (chamberState + chamberProgress) / (NUM_LOCKPICK_CHAMBER_STATES + 1)
