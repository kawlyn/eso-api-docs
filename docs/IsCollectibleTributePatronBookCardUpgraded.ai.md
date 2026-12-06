+++
title = "IsCollectibleTributePatronBookCardUpgraded"
api_version = "101051"
category = "Collectibles"
+++

# IsCollectibleTributePatronBookCardUpgraded

Checks whether a specific patron book card is upgraded.

## Signature

```lua
IsCollectibleTributePatronBookCardUpgraded(integer patronId, luaindex cardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| cardIndex | luaindex | The index of the card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCardUpgraded | bool | True if the card is upgraded, false otherwise. |

## Example

```lua
local isUpgraded = IsCollectibleTributePatronBookCardUpgraded(12345, 0)
