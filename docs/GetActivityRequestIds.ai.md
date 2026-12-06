+++
title = "GetActivityRequestIds"
api_version = "101051"
category = "General"
+++

# GetActivityRequestIds

Returns the activity ID and activity set ID for a specific activity request index.

## Signature

```lua
GetActivityRequestIds(*luaindex* _requestIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| requestIndex | luaindex | The index of the activity request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity. |
| activitySetId | integer | The ID of the activity set. |

## Example

```lua
local activeRequests = GetNumActivityRequests()
for i = 1, activeRequests do
    local activityId, activitySetId = GetActivityRequestIds(i)
    if activitySetId ~= 0 then
        -- Process activity data
    end
end
