+++
title = "DoesActivitySetHaveRewardData"
api_version = "101051"
category = "General"
+++

# DoesActivitySetHaveRewardData

Checks whether the specified activity set has reward data available.

## Signature

```lua
DoesActivitySetHaveRewardData(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The unique identifier of the activity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRewardData | bool | `true` if the activity set has reward data, otherwise `false`. |

## Example

```lua
local hasRewardData = DoesActivitySetHaveRewardData(activitySetId)
