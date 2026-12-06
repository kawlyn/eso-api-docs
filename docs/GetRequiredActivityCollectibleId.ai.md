+++
title = "GetRequiredActivityCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetRequiredActivityCollectibleId

Returns the collectible ID required for a specific activity.

## Signature

```lua
GetRequiredActivityCollectibleId(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The ID of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible required for the activity. |

## Example

```lua
local requiredCollectible = GetRequiredActivityCollectibleId(activityId)
