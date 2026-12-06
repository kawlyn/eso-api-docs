+++
title = "GetCollectibleDescription"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleDescription

Retrieves the description text for a specific collectible.

## Signature

```lua
GetCollectibleDescription(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the collectible. |

## Example

```lua
local description = GetCollectibleDescription(collectibleId)
if description ~= "" then
    local formattedDescription = ZO_CachedStrFormat(ZO_CACHED_STR_FORMAT_NO_FORMATTER, description)
    print(formattedDescription)
end
