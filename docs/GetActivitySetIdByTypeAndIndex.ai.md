+++
title = "GetActivitySetIdByTypeAndIndex"
api_version = "101051"
category = "General"
+++

# GetActivitySetIdByTypeAndIndex

Retrieves the activity set ID for a specific activity type and index.

## Signature

```lua
GetActivitySetIdByTypeAndIndex(*[LFGActivity|#LFGActivity]* _activity_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | LFGActivity | The activity type. |
| index | luaindex | The index of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set. |

## Example

```lua
local activitySetId = GetActivitySetIdByTypeAndIndex(activityType, index)
