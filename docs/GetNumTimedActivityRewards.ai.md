+++
title = "GetNumTimedActivityRewards"
api_version = "101051"
category = "General"
+++

# GetNumTimedActivityRewards

Returns the number of rewards available for the timed activity at the given index.

## Signature

```lua
GetNumTimedActivityRewards(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewards | integer | The number of rewards available for the timed activity. |

## Example

```lua
local numRewards = GetNumTimedActivityRewards(index)
