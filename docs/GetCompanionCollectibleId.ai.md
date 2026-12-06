+++
title = "GetCompanionCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetCompanionCollectibleId

Returns the collectible ID associated with the specified companion ID.

## Signature

```lua
GetCompanionCollectibleId(*integer* _companionId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| companionId | integer | The ID of the companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible associated with the companion. |

## Example

```lua
local collectibleId = GetCompanionCollectibleId(companionId)
