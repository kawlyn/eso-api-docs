+++
title = "GetCurrentCollectibleDyes"
api_version = "101051"
category = "Collectibles"
+++

# GetCurrentCollectibleDyes

Returns the dye indices for a specific collectible based on the given restyle mode.

## Signature

```lua
GetCurrentCollectibleDyes(*[RestyleMode|#RestyleMode]* _restyleMode_, *integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode to query. |
| collectibleId | integer | The ID of the collectible to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryDyeIndex | integer | The index of the primary dye. |
| secondaryDyeIndex | integer | The index of the secondary dye. |
| accentDyeIndex | integer | The index of the accent dye. |

## Example

No examples found in call sites.
