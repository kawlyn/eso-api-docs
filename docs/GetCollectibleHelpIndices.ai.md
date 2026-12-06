+++
title = "GetCollectibleHelpIndices"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleHelpIndices

Retrieves help indices for a collectible to determine if additional information is available or to navigate to specific help topics.

## Signature

```lua
GetCollectibleHelpIndices(collectibleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The category index for the collectible's help information. |
| helpIndex | luaindex:nilable | The specific index for the collectible's help information. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetCollectibleHelpIndices(collectibleId)
