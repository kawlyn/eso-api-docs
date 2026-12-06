+++
title = "GetCollectibleCategoryTypeFromLink"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleCategoryTypeFromLink

Returns the collectible category type associated with the provided item link string.

## Signature

```lua
GetCollectibleCategoryTypeFromLink(string link)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryType | CollectibleCategoryType | The collectible category type of the item link. |

## Example

```lua
local itemLink = "someItemLinkString"
local categoryType = GetCollectibleCategoryTypeFromLink(itemLink)
