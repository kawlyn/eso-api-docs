+++
title = "GetScriptProfilerRecordInfo"
api_version = "101051"
category = "General"
+++

# GetScriptProfilerRecordInfo

Retrieves information about a specific script profiler record, including its start and end times, data type, and caller index.

## Signature

```lua
GetScriptProfilerRecordInfo(luaindex frameIndex, luaindex recordIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| frameIndex | luaindex | Index of the frame to query. |
| recordIndex | luaindex | Index of the record within the frame to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| recordDataIndex | luaindex | Index of the record data. |
| startTimeNS | number | Start time in nanoseconds. |
| endTimeNS | number | End time in nanoseconds. |
| callerRecordIndex | luaindex:nilable | Index of the calling record, or nil. |
| recordDataType | [ScriptProfilerRecordDataType|#ScriptProfilerRecordDataType] | Type of the record data. |

## Example

```lua
local recordDataIndex, startTimeNS, endTimeNS, calledByRecordIndex, recordDataType = GetScriptProfilerRecordInfo(frameIndex, recordIndex)
local timeMS = (endTimeNS - startTimeNS) / (1000*1000)
