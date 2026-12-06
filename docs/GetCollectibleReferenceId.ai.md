+++
title = "GetCollectibleReferenceId"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleReferenceId

Returns the reference ID associated with a given collectible ID.

## Signature

```lua
GetCollectibleReferenceId(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| referenceId | integer | The reference ID for the collectible. |

## Example

```lua
local collectibleId = 12345
local referenceId = GetCollectibleReferenceId(collectibleId)
