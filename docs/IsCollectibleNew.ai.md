+++
title = "IsCollectibleNew"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleNew

Checks if a collectible is new for the current account.

## Signature

```lua
IsCollectibleNew(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isNew | bool | True if the collectible is new, false otherwise. |

## Example

```lua
local collectibleId = 12345
local isNew = IsCollectibleNew(collectibleId)
if isNew then
    print("This collectible is new.")
end
