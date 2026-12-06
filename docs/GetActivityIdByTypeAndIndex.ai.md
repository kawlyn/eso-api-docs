+++
title = "GetActivityIdByTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetActivityIdByTypeAndIndex

Returns the activity ID for a specific LFG activity type and index.

## Signature

```lua
GetActivityIdByTypeAndIndex([LFGActivity|#LFGActivity] activity, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | LFGActivity | The type of LFG activity. |
| index | luaindex | The index of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity. |

## Example

```lua
local activityId = GetActivityIdByTypeAndIndex(activityType, index)
