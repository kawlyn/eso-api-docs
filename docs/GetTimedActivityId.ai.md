+++
title = "GetTimedActivityId"
api_version = "101051"
category = "General"
+++

# GetTimedActivityId

Returns the timed activity ID for a given index.

## Signature

```lua
GetTimedActivityId(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timedActivityId | integer | The timed activity ID. |

## Example

```lua
local timedActivityId = GetTimedActivityId(1)
