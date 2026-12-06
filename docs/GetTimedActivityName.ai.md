+++
title = "GetTimedActivityName"
api_version = "101051"
category = "General"
+++

# GetTimedActivityName

Returns the name of a timed activity based on the provided index.

## Signature

```lua
GetTimedActivityName(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityName | string | The name of the timed activity. |

## Example

```lua
local name = GetTimedActivityName(1)
