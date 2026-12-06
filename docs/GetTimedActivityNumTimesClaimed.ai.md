+++
title = "GetTimedActivityNumTimesClaimed"
api_version = "101051"
category = "General"
+++

# GetTimedActivityNumTimesClaimed

Returns the number of times a timed activity has been claimed.

## Signature

```lua
GetTimedActivityNumTimesClaimed(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTimesClaimed | integer | The number of times the activity has been claimed. |

## Example

```lua
local count = GetTimedActivityNumTimesClaimed(1)
