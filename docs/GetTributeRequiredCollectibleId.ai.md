+++
title = "GetTributeRequiredCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetTributeRequiredCollectibleId

Returns the ID of the collectible required for Tribute.

## Signature

```lua
GetTributeRequiredCollectibleId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredCollectibleId | integer | The ID of the collectible required for Tribute. |

## Example

```lua
local collectibleId = GetTributeRequiredCollectibleId()
local isCollectibleLocked = collectibleId ~= 0 and not IsCollectibleUnlocked(collectibleId)
