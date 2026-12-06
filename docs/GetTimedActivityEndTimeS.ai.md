+++
title = "GetTimedActivityEndTimeS"
api_version = "101051"
category = "General"
+++

# GetTimedActivityEndTimeS

Returns the end time in seconds for a timed activity identified by the given index.

## Signature

```lua
GetTimedActivityEndTimeS(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| endTimeS | integer53 | The end time in seconds. |

## Example

```lua
local endTime = GetTimedActivityEndTimeS(1)
