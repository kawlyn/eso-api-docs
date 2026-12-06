+++
title = "GetTimedActivityTotalNumTimesClaimable"
api_version = "101051"
category = "General"
+++

# GetTimedActivityTotalNumTimesClaimable

Returns the total number of times a timed activity can be claimed based on the provided index.

## Signature

```lua
GetTimedActivityTotalNumTimesClaimable(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| totalNumTimesClaimable | integer | The total number of times the activity can be claimed. |

## Example

```lua
return GetTimedActivityTotalNumTimesClaimable(self.index)
