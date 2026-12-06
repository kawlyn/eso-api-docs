+++
title = "GetTimedActivityType"
api_version = "101051"
category = "General"
+++

# GetTimedActivityType

Returns the type of a timed activity based on the provided index.

## Signature

```lua
GetTimedActivityType(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityType | [TimedActivityType|#TimedActivityType] | The type of the timed activity. |

## Example

```lua
local activityType = GetTimedActivityType(1)
