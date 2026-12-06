+++
title = "GetTimeUntilCanBeTrained"
api_version = "101051"
category = "General"
+++

# GetTimeUntilCanBeTrained

Returns the time remaining and total duration in milliseconds until riding training can be performed.

## Signature

```lua
GetTimeUntilCanBeTrained()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeMs | integer | Time remaining in milliseconds until riding training can be performed. |
| totalDurationMs | integer | Total duration in milliseconds required to complete riding training. |

## Example

```lua
local timeMs, totalDurationMs = GetTimeUntilCanBeTrained()
if timeMs == 0 then
    -- Riding training is ready
end
