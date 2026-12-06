+++
title = "GetItemLinkContainerCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetItemLinkContainerCollectibleId

Returns the collectible ID associated with the provided item link.

## Signature

```lua
GetItemLinkContainerCollectibleId(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| containerCollectibleId | integer | The collectible ID associated with the item link, or 0 if none. |

## Example

```lua
local grantedCollectibleId = GetItemLinkContainerCollectibleId(itemLink)
if grantedCollectibleId > 0 then
    -- Logic to handle the collectible
end
