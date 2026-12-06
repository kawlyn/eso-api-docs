+++
title = "GetActivitySetActivityIdByIndex"
api_version = "101051"
category = "General"
+++

# GetActivitySetActivityIdByIndex

Returns the ID of the activity at a specific index within an activity set.

## Signature

```lua
GetActivitySetActivityIdByIndex(*integer* _activitySetId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set. |
| index | luaindex | The index of the activity within the set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity at the specified index. |

## Example

```lua
for activityIndex = 1, GetNumActivitySetActivities(activitySetId) do
    local activityId = GetActivitySetActivityIdByIndex(activitySetId, activityIndex)
end
