+++
title = "GetCollectibleHint"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleHint

Retrieves the hint string associated with a specific collectible ID.

## Signature

```lua
GetCollectibleHint(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to retrieve the hint for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hint | string | The hint string associated with the collectible. |

## Example

```lua
local hint = GetCollectibleHint(collectibleId)
if hint ~= "" then
    -- Use the hint string
end
