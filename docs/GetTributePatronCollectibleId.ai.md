+++
title = "GetTributePatronCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetTributePatronCollectibleId

Returns the collectible ID associated with a specific tribute patron ID.

## Signature

```lua
GetTributePatronCollectibleId(*integer* _patronId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the tribute patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID for the patron. |

## Example

```lua
local collectibleId = GetTributePatronCollectibleId(patronId)
