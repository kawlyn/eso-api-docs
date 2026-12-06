+++
title = "GetCollectibleIdFromLink"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleIdFromLink

Returns the collectible ID associated with the provided item link string.

## Signature

```lua
GetCollectibleIdFromLink(string link)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string to parse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer:nilable | The collectible ID associated with the link, or nil if the link does not represent a collectible. |

## Example

```lua
local collectibleId = GetCollectibleIdFromLink(itemLink)
if collectibleId then
    print(collectibleId)
end
