+++
title = "GetCombinationNonFragmentComponentCollectibleIds"
api_version = "101051"
category = "Collectibles"
+++

# GetCombinationNonFragmentComponentCollectibleIds

Retrieves the collectible IDs for the non-fragment components of a combination.

## Signature

```lua
GetCombinationNonFragmentComponentCollectibleIds(*integer* _combinationId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationId | integer | The ID of the combination collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nonFragmentCollectibleId | integer | The ID of the non-fragment component collectible. |

## Example

```lua
local nonFragmentComponentCollectibleIds = { GetCombinationNonFragmentComponentCollectibleIds(combinationId) }
