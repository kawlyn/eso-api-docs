+++
title = "GetScriptProfilerUserEventInfo"
api_version = "101051"
category = "General"
+++

# GetScriptProfilerUserEventInfo

Retrieves the event string associated with a specific user event record index used by the script profiler.

## Signature

```lua
GetScriptProfilerUserEventInfo(luaindex recordDataIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recordDataIndex | luaindex | An index identifying a specific user event record. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| userEventData | string | The event string associated with the record. |

## Example

```lua
local eventName = GetScriptProfilerUserEventInfo(recordDataIndex)
