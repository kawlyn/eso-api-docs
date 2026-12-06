+++
title = "StartActivityFinderSearch"
api_version = "101051"
category = "General"
+++

# StartActivityFinderSearch

Initiates a search for an activity queue and returns the result of the search attempt.

## Signature

```lua
StartActivityFinderSearch()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | ActivityQueueResult | The result of the activity finder search attempt. |

## Example

```lua
local result = StartActivityFinderSearch()
if result ~= ACTIVITY_QUEUE_RESULT_SUCCESS then
    ZO_AlertEvent(EVENT_ACTIVITY_QUEUE_RESULT, result)
end
