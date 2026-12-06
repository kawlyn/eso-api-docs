+++
title = "GetScriptProfilerCFunctionInfo"
api_version = "101051"
category = "General"
+++

# GetScriptProfilerCFunctionInfo

Retrieves the name of a C function from the profiler record data.

## Signature

```lua
GetScriptProfilerCFunctionInfo(*luaindex* _recordDataIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recordDataIndex | luaindex | An index into the profiler's record data. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| functionName | string | The name of the C function. |

## Example

```lua
data.name = GetScriptProfilerCFunctionInfo(recordDataIndex)
