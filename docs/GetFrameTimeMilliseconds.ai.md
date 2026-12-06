+++
title = "GetFrameTimeMilliseconds"
api_version = "101051"
category = "General"
+++

# GetFrameTimeMilliseconds

Returns the current frame time in milliseconds.

## Signature

```lua
GetFrameTimeMilliseconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| frameTimeInMilliseconds | integer | The current frame time in milliseconds. |

## Example

```lua
local currentTime = GetFrameTimeMilliseconds()
local futureTime = currentTime + 5000
