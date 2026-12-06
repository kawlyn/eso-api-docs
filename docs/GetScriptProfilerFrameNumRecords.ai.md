+++
title = "GetScriptProfilerFrameNumRecords"
api_version = "101051"
category = "General"
+++

# GetScriptProfilerFrameNumRecords

Returns the number of records for a specific script profiler frame.

## Signature

```lua
GetScriptProfilerFrameNumRecords(*luaindex* _frameIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| frameIndex | luaindex | Identifies a specific frame to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRecords | integer | Provides the count of records for the specified frame. |

## Example

```lua
for frameIndex = 1, GetScriptProfilerNumFrames() do
    for recordIndex = 1, GetScriptProfilerFrameNumRecords(frameIndex) do
        -- Process record
    end
end
