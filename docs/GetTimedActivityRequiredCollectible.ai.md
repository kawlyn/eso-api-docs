+++
title = "GetTimedActivityRequiredCollectible"
api_version = "101051"
category = "Collectibles"
+++

# GetTimedActivityRequiredCollectible

Returns the ID of the collectible required to participate in a timed activity.

## Signature

```lua
GetTimedActivityRequiredCollectible(timedActivityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| timedActivityId | integer | The ID of the timed activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredCollectible | integer | The ID of the required collectible. |

## Example

```lua
local requiredCollectibleId = GetTimedActivityRequiredCollectible(activityId)
