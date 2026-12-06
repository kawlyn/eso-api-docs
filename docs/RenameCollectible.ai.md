+++
title = "RenameCollectible"
api_version = "101051"
category = "Collectibles"
+++

# RenameCollectible

Renames a collectible with a specified ID and name.

## Signature

```lua
RenameCollectible(*integer* _collectibleId_, *string* _name_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to rename. |
| name | string | The new name for the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local collectibleId = 12345
local newName = "My Custom Name"
RenameCollectible(collectibleId, newName)
