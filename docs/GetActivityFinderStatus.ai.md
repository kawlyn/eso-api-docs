+++
title = "GetActivityFinderStatus"
api_version = "101051"
category = "General"
+++

# GetActivityFinderStatus

Returns the current status of the activity finder queue.

## Signature

```lua
GetActivityFinderStatus()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | ActivityFinderStatus | The current status of the activity finder queue. |

## Example

```lua
local status = GetActivityFinderStatus()
if status == ACTIVITY_FINDER_STATUS_QUEUED then
    -- Handle queued state
end
