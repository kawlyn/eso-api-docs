+++
title = "GetScriptProfilerNumFrames"
api_version = "101051"
category = "General"
+++

# GetScriptProfilerNumFrames

Returns the number of frames recorded by the script profiler.

## Signature

```lua
GetScriptProfilerNumFrames()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numFrames | integer | The number of frames recorded by the script profiler. |

## Example

```lua
local frames = GetScriptProfilerNumFrames()
