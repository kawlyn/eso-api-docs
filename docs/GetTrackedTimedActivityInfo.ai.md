+++
title = "GetTrackedTimedActivityInfo"
api_version = "101051"
category = "General"
+++

# GetTrackedTimedActivityInfo

Returns the index and encoded ID of the currently tracked timed activity.

## Signature

```lua
GetTrackedTimedActivityInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex:nilable | The index of the tracked timed activity, or nil if none is tracked. |
| timedActivityEncodedId | id64 | The encoded ID of the tracked timed activity. |

## Example

```lua
local index, timedActivityEncodedId = GetTrackedTimedActivityInfo()
