+++
title = "GetEndlessDungeonCounterValue"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonCounterValue

Returns the current value for a specified endless dungeon counter type.

## Signature

```lua
GetEndlessDungeonCounterValue(*[EndlessDungeonCounterType|#EndlessDungeonCounterType]* _counterType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| counterType | [EndlessDungeonCounterType|#EndlessDungeonCounterType] | The endless dungeon counter type to get the value for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | integer | The current value of the specified counter type. |

## Example

```lua
local value = GetEndlessDungeonCounterValue(ENDLESS_DUNGEON_COUNTER_TYPE_WIPES_REMAINING)
