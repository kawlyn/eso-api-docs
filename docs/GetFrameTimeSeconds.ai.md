+++
title = "GetFrameTimeSeconds"
api_version = "101051"
category = "General"
+++

# GetFrameTimeSeconds

Returns the current time in seconds.

## Signature

```lua
GetFrameTimeSeconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| frameTimeInSeconds | number | The current time in seconds. |

## Example

```lua
local endTime = GetFrameTimeSeconds() + delaySeconds
